#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/get_pet_labels.py
#
# PROGRAMMER: Sok Leng Chan
# DATE CREATED: 08/30/2026
# REVISED DATE:
# PURPOSE: Create the function get_pet_labels that creates the pet labels from
#          the image's filename. This function inputs:
#           - The Image Folder as image_dir within get_pet_labels function and
#             as in_arg.dir for the function call within the main function.
#          This function creates and returns the results dictionary as results_dic
#          within get_pet_labels function and as results within main.
#          The results_dic dictionary has a 'key' that's the image filename and
#          a 'value' that's a list. This list will contain the following item
#          at index 0 : pet image label (string).
#
##
# Imports python modules
from os import listdir

# TODO 2: Define get_pet_labels function below please be certain to replace None
#       in the return statement with results_dic dictionary that you create
#       with this function
#
def get_pet_labels(image_dir):
    """
    Creates a dictionary of pet labels (results_dic) based upon the filenames
    of the image files. These pet image labels are used to check the accuracy
    of the labels that are returned by the classifier function, since the
    filenames of the images contain the true identity of the pet in the image.
    Be sure to format the pet labels so that they are in all lower case letters
    and with leading and trailing whitespace characters stripped from them.
    (ex. filename = 'Boston_terrier_02259.jpg' Pet label = 'boston terrier')
    Parameters:
     image_dir - The (full) path to the folder of images that are to be
                 classified by the classifier function (string)
    Returns:
      results_dic - Dictionary with 'key' as image filename and 'value' as a
      List. The list contains for following item:
         index 0 = pet image label (string)
    """
    # Get the list of every filename inside the image folder.
    # e.g. ['Boston_terrier_02259.jpg', 'Basset_hound_01034.jpg', ...]
    # 讀取圖片資料夾入面所有檔案名稱
    in_files = listdir(image_dir)

    # This is the dictionary we will build and return: {filename: [pet_label]}
    # 呢個係要建立同回傳嘅字典：{檔案名稱: [寵物標籤]}
    results_dic = dict()

    # Loop through every filename found in the folder
    # 逐一處理資料夾入面嘅每個檔案
    for idx in range(0, len(in_files), 1):

        # Skip hidden system files (e.g. macOS '.DS_Store') that start with
        # a dot -- these aren't real pet images. Also skip anything that
        # isn't actually a .jpg/.jpeg file -- e.g. a leftover browser
        # download fragment like 'Unconfirmed 12345.crdownload' that
        # accidentally landed in the images folder. Without this check that
        # file gets treated as a "pet image" here, and later crashes
        # classifier.py because PIL can't open it as an image.
        # 跳過以 '.' 開頭嘅隱藏系統檔案 (例如 .DS_Store)，
        # 亦都跳過唔係 .jpg/.jpeg 嘅檔案 (例如瀏覽器未down完嘅
        # .crdownload 碎片檔)，否則之後 classifier() 用 PIL 打開會爆錯。
        if in_files[idx][0] != '.' and in_files[idx].lower().endswith(('.jpg', '.jpeg')):

            # Split the filename (minus extension logic isn't needed since we
            # only keep alphabetic words) into words using "_" as separator.
            # e.g. "Boston_terrier_02259.jpg" -> ['Boston', 'terrier', '02259.jpg']
            # 以底線 "_" 將檔案名稱拆成一個個字詞
            word_list_pet_image = in_files[idx].lower().split("_")

            # Build up the pet label by keeping only alphabetic words (this
            # drops the numeric id and the file extension, e.g. '02259.jpg').
            # 淨係保留純英文字母嘅字詞 (過濾走數字同副檔名)
            pet_label = ""
            for word in word_list_pet_image:
                if word.isalpha():
                    pet_label += word + " "

            # Remove the trailing space left over from the loop above, and
            # make sure everything is lower case (isalpha() words already are
            # here, but .strip() also clears leading/trailing whitespace).
            # 去除頭尾多餘嘅空白
            pet_label = pet_label.strip()

            # Add this filename -> [pet_label] pair into the results dictionary,
            # but first check the filename isn't already a key (avoids
            # accidentally overwriting an entry with a duplicate filename).
            # 加入字典之前，先檢查呢個檔案名稱係咪已經存在，避免重複覆蓋
            if in_files[idx] not in results_dic:
                results_dic[in_files[idx]] = [pet_label]
            else:
                print("** Warning: Duplicate files exist in directory:",
                      in_files[idx])

    # Replace None with the results_dic dictionary that you created with this
    # function
    return results_dic
