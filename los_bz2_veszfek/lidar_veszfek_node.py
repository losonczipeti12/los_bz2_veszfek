import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Bool


class LidarVeszekNode(Node):
    def __init__(self) -> None:
        super().__init__('lidar_veszfek_node')
        self.declare_parameter('scan_topic', '/scan')
        self.declare_parameter('veszfek_topic', '/veszfek_aktiv')
        self.declare_parameter('veszfek_tavolsag_m', 0.8)
        self.declare_parameter('latoszog_fok', 30.0)
        scan_topic = self.get_parameter('scan_topic').value
        veszfek_topic = self.get_parameter('veszfek_topic').value
        self.subscription = self.create_subscription(
            LaserScan, scan_topic, self.scan_callback, 10
        )
        self.veszfek_pub = self.create_publisher(Bool, veszfek_topic, 10)
        self.elozo_allapot = None
        self.get_logger().info(
            f'LidarVeszekNode elindult: {scan_topic} -> {veszfek_topic}'
        )

    def scan_callback(self, msg: LaserScan) -> None:
        kuszob_m = float(self.get_parameter('veszfek_tavolsag_m').value)
        latoszog_rad = math.radians(float(self.get_parameter('latoszog_fok').value))
        if msg.angle_increment == 0.0 or not msg.ranges:
            return
        min_tavolsag = None
        szog = msg.angle_min
        for tavolsag in msg.ranges:
            if -latoszog_rad <= szog <= latoszog_rad:
                if math.isfinite(tavolsag) and msg.range_min <= tavolsag <= msg.range_max:
                    if min_tavolsag is None or tavolsag < min_tavolsag:
                        min_tavolsag = tavolsag
            szog += msg.angle_increment
        veszfek_kell = min_tavolsag is not None and min_tavolsag < kuszob_m
        kimenet = Bool()
        kimenet.data = veszfek_kell
        self.veszfek_pub.publish(kimenet)
        if veszfek_kell != self.elozo_allapot:
            if veszfek_kell:
                self.get_logger().warn(
                    f'VESZFEK AKTIV! Legkozelebbi akadaly: {min_tavolsag:.2f} m '
                    f'(kuszob: {kuszob_m:.2f} m)'
                )
            elif min_tavolsag is not None:
                self.get_logger().info(
                    f'Biztonsagos haladas. Legkozelebbi akadaly: {min_tavolsag:.2f} m'
                )
            else:
                self.get_logger().info(
                    'Biztonsagos haladas. Nincs ervenyes akadaly a zonaban.'
                )
            self.elozo_allapot = veszfek_kell


def main(args=None) -> None:
    rclpy.init(args=args)
    node = LidarVeszekNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
