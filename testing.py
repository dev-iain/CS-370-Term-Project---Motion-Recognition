import cv2 as cv
import numpy as np
import time

print("OpenCV:", cv.__version__)

source = cv.VideoCapture(0)

if not source.isOpened():
    print("Could not open source")
else:
    print("Source successfully opened")

read_bool, frame = source.read()
if not read_bool:
    print("Did not read")

def get_min_delta(threshold):
    read_bool, frame = source.read()
    if not read_bool:
        print("Did not read")
    shape_list = frame.shape
    height = shape_list[0]
    width = shape_list[1]
    total_pixels = height * width
    min_pixels = (int)(threshold * total_pixels)
    return min_pixels

def capture(px_threshold, min_px):
    prev_frame = None
    i = 0
    while True:
        read_bool, frame = source.read()
        if not read_bool:
            print("Did not read")
            break
        curr_frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        #absdiff returns array of pixel changes
        if prev_frame is not None:
            diff_arr = cv.absdiff(prev_frame, curr_frame)
            #cv.threshold returns the difference in numerical pixel changes
            _, thresh = cv.threshold(diff_arr, px_threshold, 255, cv.THRESH_BINARY) 
            changed_px = cv.countNonZero(thresh)
            print(changed_px)
            if(changed_px >= min_px):
                print("Motion detected")
                cv.imwrite(f"output/image{i}.png", curr_frame)
        prev_frame = curr_frame
        i+= 1
get_min_delta(0.1)
capture(25, get_min_delta(0.1))