import pandas as pd
from PIL import Image
import numpy as np
import math
import pytesseract
from datetime import datetime, timedelta
import os
import matplotlib.image as mpimg
import tempfile
from datetime import datetime

# Define pixel colors for sleep stages
NotInBed = [255, 255, 255]
Awake = [240, 190, 9]
REM = [142, 194, 251]
LightSleep = [85, 139, 247]
DeepSleep = [38, 74, 160]

file = "Mention screenshot"
csv_path = "/"
# Function to determine sleep stage based on pixel color
def isAwake(pixel):
    pixel = pixel[:3]  # Keep the first three elements to match the shape of Awake
    return math.sqrt(np.square(pixel - np.array(Awake)).mean()) < 15

def isREM(pixel):
    pixel = pixel[:3]  # Keep the first three elements to match the shape of Awake
    return math.sqrt(np.square(pixel - np.array(REM)).mean()) < 15

def isLightSleep(pixel):
    pixel = pixel[:3]  # Keep the first three elements to match the shape of Awake
    return math.sqrt(np.square(pixel - np.array(LightSleep)).mean()) < 15

def isDeepSleep(pixel):
    pixel = pixel[:3]  # Keep the first three elements to match the shape of Awake
    return math.sqrt(np.square(pixel - np.array(DeepSleep)).mean()) < 15

from typing import Any, Union, Literal

def assign_sleep_mode(pixel: Any, current_mode: Any) -> Union[Any, Literal[1, 2, 3, 4, 0]]:
    if current_mode == 0:
        if isAwake(pixel):
            return 1
        if isREM(pixel):
            return 2
        if isLightSleep(pixel):
            return 3
        if isDeepSleep(pixel):
            return 4
    elif current_mode in (1, 2, 3, 4):
        if isAwake(pixel) or isREM(pixel) or isLightSleep(pixel) or isDeepSleep(pixel):
            return 0
    return current_mode

def process_sleep_data(image_path,csv_path):
    screenshot = mpimg.imread(image_path)

    temp_image = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
    temp_image_name = temp_image.name
    mpimg.imsave(temp_image_name, screenshot)
    temp_image.close()

    im = Image.open(temp_image_name)
    im = im.resize((700, 1600))

    left_data = 50
    top_data = 580
    right_data = 650
    bottom_data = im.height // 2

    cropped_im = im.crop((left_data, top_data, right_data, bottom_data))

    left = int(im.width / 14)
    top = im.height / 2 + 60
    right = im.width - 50
    bottom = im.height / 2 + 95
    im2 = im.crop((left, top, right, bottom))

    timing_data = [[0, 0]]
    cm, pm = 0, 0

    for x in range(cropped_im.width):
        for y in range(cropped_im.height):
            cm = assign_sleep_mode(cropped_im.getpixel((x, y)), cm)
            if cm != pm:
                if cm != 0:
                    timing_data.append([x, cm])
                pm = cm

    flag = 0
    for x in reversed(range(cropped_im.width)):
        for y in range(cropped_im.height):
            cm = assign_sleep_mode(cropped_im.getpixel((x, y)), cm)
            if cm != pm:
                if cm != 0:
                    last_pval = x
                    flag = 1
                    break
                pm = cm
        if flag == 1:
            break

    df = pd.DataFrame(timing_data, columns=['pixel_numer', 'label'])
    df = df.iloc[1:]

    custom_oem = r'digits --oem 1 --psm 6 -c tessedit_char_whitelist=0123456789:'

    time_str = pytesseract.image_to_string(im2, config=custom_oem)
    lines = time_str.split('\n')

    ST, ET = time_str.split(" ")
    ET, _ = ET.split("\n")
    st_time = datetime.strptime(ST, '%H:%M')
    et_time = datetime.strptime(ET, '%H:%M')

    if et_time < st_time:
        total_time = ((et_time.hour + 24) * 60 + et_time.minute) - ((st_time.hour * 60) + st_time.minute)
    else:
        total_time = ((et_time.hour * 60) + et_time.minute) - ((st_time.hour * 60) + st_time.minute)

    min_pval = df['pixel_numer'].min()
    p_time = total_time / (last_pval - min_pval)

    def get_time(row):
        time_minut = (row['pixel_numer'] - min_pval) * p_time
        time_hr = int(time_minut / 60)
        time_minut = time_minut % 60
        time_stamp = st_time + timedelta(hours=time_hr, minutes=time_minut)
        time_str = time_stamp.strftime('%H:%M')
        return time_str

    df['start_time'] = df.apply(get_time, axis=1)
    end_time = df['start_time'].iloc[1:].tolist()
    end_time.append(et_time.strftime('%H:%M'))
    df["end_time"] = end_time

    df = df.drop_duplicates()

    rearranged_data = []

    for _, row in df.iterrows():
        current_time = datetime.strptime(row['start_time'], '%H:%M')
        end_time = datetime.strptime(row['end_time'], '%H:%M')
        label = row['label']

        while current_time <= end_time:
            unix_time = int(current_time.timestamp())
            rearranged_data.append({'unixtime': unix_time, 'Time': current_time.strftime('%H:%M:%S'), 'label': label})
            current_time += timedelta(seconds=1)

    new_df = pd.DataFrame(rearranged_data)

    value_mapping = {
        0: 'NotInBed',
        1: 'Awake',
        2: 'REM',
        3: 'LightSleep',
        4: 'DeepSleep'
    }

    new_df['label'] = new_df['label'].replace(value_mapping)

    now = datetime.now()
    timestamp = now.strftime("%d-%m-%Y_%H-%M_%s")
    file_name = rf"{csv_path}\SleepCycle_{timestamp}.csv"
    new_df.to_csv(file_name, index=False)

if __name__ == "__main__":
    process_sleep_data(file,csv_path)
