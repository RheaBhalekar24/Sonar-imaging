from ultralytics import YOLOWorld


# test image 
test_img = 'datasets/enochkwatehdongbo/seabedobjects-klsg-dataset/versions/1/train/images/000001_jpg.rf.2fa1cc60e74968e8a2d4710607582135.jpg'
img1 = 'river.jpg'
# Initialise YOlO model 
model = YOLOWorld("yolov8s-world.pt")
results = model.predict(img1)

results[0].show()