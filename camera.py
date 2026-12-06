#!/usr/bin/env python3
# -*- coding: utf-8 -*-


import os
import sys
import cv2



FILE_PATH = os.path.join("/tmp", "wc.png")



def get(source: int = 0) -> bool:
    try:
        vcap = cv2.VideoCapture(source)
    except Exception as e:
        print(e, file=sys.stderr)
        return False

    ret, img = vcap.read()
    if not ret:
        print(f"could not read from video source {source}", file=sys.stderr)
        vcap.release()
        return False

    vcap.release()

    ret = cv2.imwrite(FILE_PATH, img)
    if not ret:
        print("could not save image", file=sys.stderr)
        return False

    return True




if __name__ == "__main__":
    source = 0

    if len(sys.argv) > 1:
        try:
            source = int(sys.argv[1])
        except Exception as e:
            print(e, file=sys.stderr)

    get(source)
