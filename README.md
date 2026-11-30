# los_bz2_veszfek

Python-alapú **LiDAR vészfék és akadályfigyelő rendszer** ROS 2 Humble környezetben (`sensor_msgs/msg/LaserScan` feldolgozásával). A csomag az előre irányított látószög-tartományban vizsgálja az érvényes távolságméréseket, a legközelebbi akadály távolsága alapján kiadja a vészfék állapotot (`/veszfek_aktiv`), valamint RViz-ben megjeleníthető marker üzenetet publikál (`/veszfek_marker`).

## Működés és topicok

- **Feliratkozott topic (`scan_topic`, alapértelmezett: `/scan`):** `sensor_msgs/msg/LaserScan` üzenetek fogadása.
- **Kiadott vészfék topic (`veszfek_topic`, alapértelmezett: `/veszfek_aktiv`):** `std_msgs/msg/Bool` — `true`, ha a vizsgált látószögön belül van érvényes akadály a `veszfek_tavolsag_m` küszöbértéknél közelebb.
- **Kiadott marker topic (`marker_topic`, alapértelmezett: `/veszfek_marker`):** `visualization_msgs/msg/Marker` — a legközelebbi észlelt akadály pozícióját jelzi (piros gömb aktív vészféknél, zöld gömb biztonságos tartományban).

### Főbb node-paraméterek

- `scan_topic` (`string`, alapértelmezett: `/scan`)
- `veszfek_topic` (`string`, alapértelmezett: `/veszfek_aktiv`)
- `marker_topic` (`string`, alapértelmezett: `/veszfek_marker`)
- `veszfek_tavolsag_m` (`double`, alapértelmezett: `0.8`)
- `latoszog_fok` (`double`, alapértelmezett: `30.0`, fél-látószög fokban, azaz `[-latoszog_fok, +latoszog_fok]`)

## Fordítás és futtatás

A workspace feltételezett helye: `~/ros2_ws`.

```bash
export ROS_DOMAIN_ID=73
source /opt/ros/humble/setup.bash
cd ~/ros2_ws
colcon build --packages-select los_bz2_veszfek --symlink-install
source ~/ros2_ws/install/setup.bash
```

Indítás launch fájllal (paraméterek felülírása is lehetséges):

```bash
export ROS_DOMAIN_ID=73
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 launch los_bz2_veszfek veszfek.launch.py veszfek_tavolsag_m:=0.8 latoszog_fok:=30.0
```

Teszt `LaserScan` üzenet küldése és a kimenetek ellenőrzése másik terminálban:

```bash
export ROS_DOMAIN_ID=73
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 topic pub --once /scan sensor_msgs/msg/LaserScan '{header: {frame_id: "laser"}, angle_min: -0.5, angle_max: 0.5, angle_increment: 0.1, range_min: 0.1, range_max: 10.0, ranges: [2.5, 2.5, 2.5, 2.5, 0.4, 2.5, 2.5, 2.5, 2.5, 2.5, 2.5], intensities: []}'
ros2 topic echo /veszfek_aktiv --once
ros2 topic echo /veszfek_marker --once
```

## Teszt és futási eredmények

![Vészfék teszt kimenet](img/veszfek_teszt.png)

![Vészfék launch és node futás](img/veszfek_futas.png)

## Források és hivatkozások

- Alap csomagsablon: `sze-info/ros2_py_template` (ROS 2 Humble Python csomagsablon).
- ROS 2 Humble dokumentáció (`rclpy`, `sensor_msgs/msg/LaserScan`, `visualization_msgs/msg/Marker`, launch rendszer): https://docs.ros.org/en/humble/

## Mesterséges intelligencia (AI) használatának jelzése

A projekt fejlesztése, hibakeresése, tesztelési lépéseinek összeállítása és a dokumentáció strukturálása során AI-alapú asszisztenst használtam támogatásként; a kód futtatása, ellenőrzése és a repóba történő véglegesítése saját környezetben történt.

### RViz vizualizáció

Aktív vészfék (közeli akadály, piros marker):
![Aktív vészfék RViz-ben](img/rviz_veszfek_aktiv.png)

Biztonságos állapot (távolabbi akadály, zöld marker):
![Biztonságos állapot RViz-ben](img/rviz_veszfek_szabad.png)
