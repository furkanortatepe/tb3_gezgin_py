# tb3_gezgin_py

Ubuntu 22.04 ve ROS 2 Humble üzerinde `turtlebot3_world` ortamının SLAM ile çıkarılan haritasında TurtleBot3'ü parametre dosyasından (`config/noktalar.yaml`) okunan 5 ayrı noktaya sırayla götüren paket. Her noktaya ulaşıldığında varış sonucu ekrana yazdırılır.

## Komutlar

### 1. SLAM ile Harita Çıkarma

```bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

```bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True
```

```bash
export TURTLEBOT3_MODEL=burger
ros2 run turtlebot3_teleop teleop_keyboard
```

Haritayı `~/map` olarak kaydetme:

```bash
ros2 run nav2_map_server map_saver_cli -f ~/map
```

Harita kaydedildikten sonra tüm terminaller kapatılır ve harita dosyaları paket içine kopyalanır:

```bash
cp ~/map.pgm ~/map.yaml ~/turtlebot3_ws/src/tb3_gezgin_py/maps/
```

### 2. Paketi Derleme

```bash
cd ~/turtlebot3_ws
colcon build --packages-select tb3_gezgin_py
source install/setup.bash
```

### 3. Haritada 5 Noktaya Gezinme

1. Terminal:
```bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

2. Terminal:
```bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True map:=$HOME/map.yaml
```

3. Terminal:
```bash
source ~/turtlebot3_ws/install/setup.bash
ros2 run tb3_gezgin_py gezgin --ros-args --params-file ~/turtlebot3_ws/src/tb3_gezgin_py/config/noktalar.yaml
```

## RViz2 Ekran Görüntüsü

![RViz2](rviz2.png)
