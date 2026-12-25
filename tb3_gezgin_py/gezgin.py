import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


def nokta_olustur(nav, x, y):
    poz = PoseStamped()
    poz.header.frame_id = 'map'
    poz.header.stamp = nav.get_clock().now().to_msg()
    poz.pose.position.x = float(x)
    poz.pose.position.y = float(y)
    poz.pose.orientation.w = 1.0
    return poz


def main(args=None):
    rclpy.init(args=args)

    param_node = rclpy.create_node('gezgin')
    param_node.declare_parameter('noktalar_x', [1.45, 2.55, 3.6, 2.55, 1.45])
    param_node.declare_parameter('noktalar_y', [0.0, 0.0, 0.5, 1.05, 1.05])

    x_listesi = param_node.get_parameter('noktalar_x').value
    y_listesi = param_node.get_parameter('noktalar_y').value
    param_node.destroy_node()

    nav = BasicNavigator()

    baslangic = nokta_olustur(nav, 0.0, 0.0)
    nav.setInitialPose(baslangic)
    nav.waitUntilNav2Active()

    for i in range(len(x_listesi)):
        x = x_listesi[i]
        y = y_listesi[i]
        print(f'{i + 1}. noktaya gidiliyor: ({x}, {y})')

        hedef = nokta_olustur(nav, x, y)
        nav.goToPose(hedef)

        while not nav.isTaskComplete():
            pass

        sonuc = nav.getResult()
        if sonuc == TaskResult.SUCCEEDED:
            print(f'{i + 1}. nokta ({x}, {y}) -> Hedefe ulasildi.')
        elif sonuc == TaskResult.CANCELED:
            print(f'{i + 1}. nokta ({x}, {y}) -> Gorev iptal edildi.')
        elif sonuc == TaskResult.FAILED:
            print(f'{i + 1}. nokta ({x}, {y}) -> Hedefe ulasilamadi!')

    print('Tum noktalar tamamlandi.')
    nav.lifecycleShutdown()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
