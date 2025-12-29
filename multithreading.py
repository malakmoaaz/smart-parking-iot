import threading

t1 = threading.Thread(target=slot_detection)
t2 = threading.Thread(target=gate_detection)
t3 = threading.Thread(target=rfid_or_camera)
t4 = threading.Thread(target=ai_processing)
t5 = threading.Thread(target=blynk_update)

t1.start()
t2.start()
t3.start()
t4.start()
t5.start()
