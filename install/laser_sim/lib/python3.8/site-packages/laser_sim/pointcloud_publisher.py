import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2
from sensor_msgs.msg import PointField
import numpy as np
import struct

class PointCloudPublisher(Node):
    def __init__(self):
        super().__init__('pointcloud_publisher')

        self.pub = self.create_publisher(
            PointCloud2,
            '/pointcloud',
            10
        )

        self.timer = self.create_timer(0.1, self.publish_cloud)
        self.get_logger().info("PointCloud2 publisher started")

    def publish_cloud(self):
        cloud = PointCloud2()
        cloud.header.frame_id = 'laser_frame'
        cloud.header.stamp = self.get_clock().now().to_msg()

        cloud.height = 1
        cloud.width = 360
        cloud.is_dense = False
        cloud.is_bigendian = False

        cloud.fields = [
            PointField(name='x', offset=0, datatype=PointField.FLOAT32, count=1),
            PointField(name='y', offset=4, datatype=PointField.FLOAT32, count=1),
            PointField(name='z', offset=8, datatype=PointField.FLOAT32, count=1),
        ]

        cloud.point_step = 12
        cloud.row_step = cloud.point_step * cloud.width

        # 构造点云数据（确保一定是 bytes）
        points = []
        for i in range(360):
            angle = i * 0.01745
            x = 3.0 * np.cos(angle)
            y = 3.0 * np.sin(angle)
            z = 0.1 * np.sin(angle * 2)

            packed = struct.pack('fff', float(x), float(y), float(z))
            points.append(packed)

        cloud.data = b''.join(points)
        self.pub.publish(cloud)

def main(args=None):
    rclpy.init(args=args)
    node = PointCloudPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()