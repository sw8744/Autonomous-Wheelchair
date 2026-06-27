import time
import serial
from rplidar import RPLidar

arduino = serial.Serial('COM4', 9600)
lidar = RPLidar('COM3', baudrate=115200, timeout=3)

try:
    print("▶️ 출발: 직진 명령 전송")
    arduino.write(b'straight\n')

    for scan in lidar.iter_scans():
        obstacle_detected_left = False
        obstacle_detected_right = False

        for quality, angle, distance in scan:
            if (angle <= 60) and 0 < distance < 700:
                obstacle_detected_left = True
                break
	    
            if (angle >= 300) and 0 < distance < 700:
                obstacle_detected_right = True
                break

        if obstacle_detected_left:
            print("🔄 오른쪽 장애물 감지됨 → 왼쪽 회전")
            arduino.write(b'turn_right\n')

	
        elif obstacle_detected_right:
            print("🔄 왼쪽 장애물 감지됨 → 오른쪽 회전")
            arduino.write(b'turn_left\n')

        else:
            print("🟢 직진 계속")
            arduino.write(b'straight\n')


except KeyboardInterrupt:
    print("⛔ 수동 종료")
    arduino.write(b'stop\n')

except:
     print("⛔ 수동 종료")
     arduino.write(b'stop\n')

finally:
    lidar.stop_motor()
    lidar.stop()
    lidar.disconnect()
    arduino.close()
