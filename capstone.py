import cv2
import mediapipe as mp
import math
import time 
import pyfirmata

print ('!'*100)
print ('!'*100)
port = input ("port :")
pin1 = int(input ("servo 1 :"))
pin2 = int(input ("servo 2 :"))
pin3 = int(input ("servo 3 :"))
pin4 = int(input ("servo 4 :"))
pin5 = int(input ("servo 5 :"))






cam = cv2.VideoCapture(1)
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_drawer = mp.solutions.drawing_utils
tip_ids = [4,8,12,16,20]
finger_1_2 = 0
finger_2_2 = 0
finger_3_2 = 0
finger_4_2 = 0
finger_5_2 = 0
finger_1_6 = 0
finger_2_6 = 0
finger_3_6 = 0
finger_4_6 = 0
finger_5_6 = 0
finger_1_5_m = 0
finger_2_5_m = 0
finger_3_5_m = 0
finger_4_5_m = 0
finger_5_5_m = 0
finger_1_5_i = 0
finger_2_5_i = 0
finger_3_5_i = 0
finger_4_5_i = 0
finger_5_5_i = 0
landmark_color = mp_drawer.DrawingSpec(color=(0, 0, 255), thickness=3) 
connection_color = mp_drawer.DrawingSpec(color=(255, 0, 0), thickness=2) 
try : 

    arduino = pyfirmata.Arduino('COM3')
    servo_1_pin = pin1
    arduino.digital[servo_1_pin].mode = 3
    servo_2_pin = pin2
    arduino.digital[servo_2_pin].mode = 3
    servo_3_pin = pin3
    arduino.digital[servo_3_pin].mode = 3
    servo_4_pin = pin4
    arduino.digital[servo_4_pin].mode = 3
    servo_5_pin = pin5
    arduino.digital[servo_5_pin].mode = 3
except:
    print ('Please connect the arduino')

num = 0 
num_2 = 0
num_3 = 0
num_4 = 0 

text_1 = "Please,open your hand"
x_1 = 0
x_2 =0 
x_3 = 0
x_4 = 0
x_5 = 0
cx_1 = -1000
cx_2 = -1000
cx_3 = -1000
cy_1 = -1000
cy_2 = -1000
cy_3 = -1000
col_1 = (0,255,0)
col_2 = (0,255,0)
col_3 = (0,255,0)

while True:
    success, img = cam.read()
    img = cv2.flip(img, 1)
    lm_list = []
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    
    
    if results.multi_hand_landmarks:
        
        for handlms in results.multi_hand_landmarks:

            for id,lm in enumerate(handlms.landmark):
                h, w ,c =img.shape
                cx, cy = int (lm. x  * w ),int(lm. y * h )
                lm_list.append  ([id , cx , cy])

            mp_drawer.draw_landmarks(
                img, 
                handlms, 
                mp_hands.HAND_CONNECTIONS, 
                landmark_drawing_spec=landmark_color,
                connection_drawing_spec=connection_color
            )
            cv2.circle (img , (cx_1 , cy_1),5 ,col_1 , 5)
            cv2.circle (img , (cx_2 , cy_2),5 ,col_1 , 5)
            cv2.circle (img , (cx_3 , cy_3),5 ,col_1 , 5)
            if len(lm_list) == 21 :
                finger_0_x = lm_list [0][1]
                finger_0_y = lm_list [0][2]
                finger_1_x = lm_list [4][1]
                finger_1_y = lm_list [4][2]
                finger_2_x = lm_list [8][1]
                finger_2_y = lm_list [8][2]
                finger_3_x = lm_list [12][1]
                finger_3_y = lm_list [12][2]
                finger_4_x = lm_list [16][1]
                finger_4_y = lm_list [16][2]
                finger_5_x = lm_list [20][1]
                finger_5_y = lm_list [20][2]

                fingers = []
                if num == 0 : 
                    cv2.putText (img, text_1, (150,100) , cv2.FONT_HERSHEY_COMPLEX , 1 ,(255,255,255), 2, cv2.LINE_AA)
                   
                    if finger_1_y > finger_4_y :
                        if lm_list [tip_ids[0]][1] > lm_list[tip_ids[0]-2][1]:
                            fingers.append(1)
                    else : 
                        fingers.append(0)
                    if finger_1_y > finger_4_y :
                        if lm_list [tip_ids[0]][1] < lm_list[tip_ids[0]-2][1]:
                            fingers.append(1)
                    else : 
                        fingers.append(0)

                    for tip in range (1,5):
                        
                        if lm_list [tip_ids[tip]][2] < lm_list[tip_ids[tip]-2][2]:
                            fingers.append(1)

                        else : 
                            fingers.append(0)
                        if len(fingers) == 5 :
                            fingers_2 = (fingers[0]+fingers[1]+fingers[2]+fingers[3]+fingers[4])
                            print (fingers_2)
                            if fingers_2 <5 and fingers_2> 0 :
                                text_1 = "Please,open your hand"
                                

                            if fingers_2 == 5 :
                                time.sleep (2)
                           
                                for v in range (10):
                                    le_fin_1 = math.hypot(finger_0_x - finger_1_x , finger_0_y - finger_1_y)
                                    finger_1_5_m = le_fin_1
                                    le_fin_2 = math.hypot(finger_0_x - finger_2_x , finger_0_y - finger_2_y)
                                    finger_2_5_m = le_fin_2
                                    le_fin_3 = math.hypot(finger_0_x - finger_3_x , finger_0_y - finger_3_y)
                                    finger_3_5_m = le_fin_3
                                    le_fin_4 = math.hypot(finger_0_x - finger_4_x , finger_0_y - finger_4_y)
                                    finger_4_5_m = le_fin_4
                                    le_fin_5 = math.hypot(finger_0_x - finger_5_x , finger_0_y - finger_5_y)
                                    finger_5_5_m = le_fin_5
                                    cx_1 = finger_0_x
                                    cy_1 = finger_0_y
                                    cx_2 = finger_1_x 
                                    cy_2 = finger_1_y
                                    cx_3 = finger_5_x 
                                    cy_3 = finger_5_y
                                    
                                num_2 = 1

                           
                        if num_2 == 1 :
                            text_1 = "Please,close your hand"
                            
                            
                            if fingers_2 == 0:
                                time.sleep (2)
                                for i in range (10): 

                                    le_fin_1_0 = math.hypot(finger_0_x - finger_1_x , finger_0_y - finger_1_y)
                                    finger_1_5_i = le_fin_1_0
                                    le_fin_2_0 = math.hypot(finger_0_x - finger_2_x , finger_0_y - finger_2_y)
                                    finger_2_5_i = le_fin_2_0
                                    le_fin_3_0 = math.hypot(finger_0_x - finger_3_x , finger_0_y - finger_3_y)
                                    finger_3_5_i = le_fin_3_0
                                    le_fin_4_0 = math.hypot(finger_0_x - finger_4_x , finger_0_y - finger_4_y)
                                    finger_4_5_i = le_fin_4_0
                                    le_fin_5_0 = math.hypot(finger_0_x - finger_5_x , finger_0_y - finger_5_y)
                                    finger_5_5_i = le_fin_5_0

                                text_1 = 'detcted'


                            if fingers_2 == 0 : 
                                num = 1
                if num == 1 :
                    
                    while x_1 < 5 :
                        le_fin_1_2 = math.hypot(finger_0_x - finger_1_x , finger_0_y - finger_1_y)
                        finger_1_3 = (le_fin_1_2 - finger_1_2)
                        finger_1_2 = le_fin_1_2
                        x_1 = x_1 + 1
                        num_3 = num_3 + 1
                    
                    while x_2 < 5 :
                        le_fin_2_2 = math.hypot(finger_0_x - finger_2_x , finger_0_y - finger_2_y)
                        finger_2_3 = (le_fin_2_2 - finger_2_2)
                        finger_2_2 = le_fin_2_2
                        x_2 = x_2 + 1
                        num_3 = num_3 + 1
                    
                    while x_3 < 5 :
                        le_fin_3_2 = math.hypot(finger_0_x - finger_3_x , finger_0_y - finger_3_y)
                        finger_3_3 = (le_fin_3_2 - finger_3_2)
                        finger_3_2 = le_fin_3_2
                        x_3 = x_3 + 1
                        num_3 = num_3 + 1
                    
                    while x_4 < 5 :
                        le_fin_4_2 = math.hypot(finger_0_x - finger_4_x , finger_0_y - finger_4_y)
                        finger_4_3 = (le_fin_4_2 - finger_4_2)
                        finger_4_2 = le_fin_4_2
                        x_4 = x_4 + 1
                        num_3 = num_3 + 1
                    
                    while x_5 < 5 :
                        le_fin_5_2 = math.hypot(finger_0_x - finger_5_x , finger_0_y - finger_5_y)
                        finger_4_3 = (le_fin_5_2 - finger_5_2)
                        finger_5_2 = le_fin_5_2
                        x_5 = x_5 + 1
                        num_3 = num_3 + 1
                    if num_3 == 25 :
                        ### finger 1 ###
                        le_fin_1_2 = math.hypot(finger_0_x - finger_1_x , finger_0_y - finger_1_y)
                        finger_1_3 = (le_fin_1_2 - finger_1_5_i)
                        finger_1_4 =round ((180/(finger_1_5_m - finger_1_5_i)) * finger_1_3)
                        if finger_1_4 < 5 :
                            finger_1_4 = 0               
                        if finger_1_4 > 170 : 
                            finger_1_4 = 180 
                        #arduino.write((str(int(finger_1_4)) + '\n').encode())
                        try :
                            arduino.digital[servo_1_pin].write(finger_1_4 / 180)
                        except:
                            print ("there is not arduino connected")
                        print ('move servo finger 1 to ',finger_1_4,"∘")
                        print ('_'*70)
                        ### finger 2 ###
                        le_fin_2_2 = math.hypot(finger_0_x - finger_2_x , finger_0_y - finger_2_y)
                        finger_2_3 = (le_fin_2_2 - finger_2_5_i)
                        finger_2_4 = round((180/(finger_2_5_m - finger_2_5_i)) * finger_2_3)
                        if finger_2_4 < 5 :
                            finger_2_4 = 0               
                        if finger_2_4 > 170 : 
                            finger_2_4 = 180 
                        #arduino.write((str(int(finger_2_4)) + '\n').encode())
                        try:
                            arduino.digital[servo_2_pin].write(finger_2_4 / 180)
                        except:
                            print ("there is not arduino connected")
                        print ('move servo finger 2 to ',finger_2_4,"∘")
                        print ('_'*70)
                        ### finger 3 ###
                        le_fin_3_2 = math.hypot(finger_0_x - finger_3_x , finger_0_y - finger_3_y)
                        finger_3_3 = (le_fin_3_2 - finger_3_5_i)
                        finger_3_4 = round((180/(finger_3_5_m - finger_3_5_i)) * finger_3_3)
                        if finger_3_4 < 5 :
                            finger_3_4 = 0               
                        if finger_3_4 > 170 : 
                            finger_3_4 = 180 
                        #arduino.write((str(int(finger_3_4)) + '\n').encode())
                        try:
                            arduino.digital[servo_3_pin].write(finger_3_4 / 180)
                        except:
                            print ("there is not arduino connected")
                        print ('move servo finger 3 to ',finger_3_4,"∘")
                        print ('_'*70)
                         ### finger 4 ###
                        le_fin_4_2 = math.hypot(finger_0_x - finger_4_x , finger_0_y - finger_4_y)
                        finger_4_3 = (le_fin_4_2 - finger_4_5_i)
                        finger_4_4 = round((180/(finger_4_5_m - finger_4_5_i)) * finger_4_3)
                        if finger_4_4 < 5 :
                            finger_4_4 = 0               
                        if finger_4_4 > 170 : 
                            finger_4_4 = 180 
                        #arduino.write((str(int(finger_4_4)) + '\n').encode())
                        try:
                            arduino.digital[servo_4_pin].write(finger_4_4 / 180)
                        except:
                            print ("there is not arduino connected")
                        print ('move servo finger 4 to ',finger_4_4,"∘")
                        print ('_'*70)
                        ### finger 5 ###
                        le_fin_5_2 = math.hypot(finger_0_x - finger_5_x , finger_0_y - finger_5_y)
                        finger_5_3 = (le_fin_5_2 - finger_5_5_i)
                        finger_5_4 = round((180/(finger_5_5_m - finger_5_5_i)) * finger_5_3)
                        if finger_5_4 < 5 :
                            finger_5_4 = 0               
                        if finger_5_4 > 170 : 
                            finger_5_4 = 180 
                        #arduino.write((str(int(finger_5_4)) + '\n').encode())
                        try:
                            arduino.digital[servo_5_pin].write(finger_5_4 / 180)
                        except:
                            print ("there is not arduino connected")
                        print ('move servo finger 5 to ',finger_5_4,"∘")
                        print ('_'*70)
                        print ('#'*70)
                        print ('#'*70)

    cv2.imshow("Hand tracker", img)

    if cv2.waitKey(5) & 0xFF == 27:
        break 