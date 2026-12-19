#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/classify_images.py
#
# PROGRAMMER: Sok Leng Chan
# DATE CREATED: 08/30/2026
# REVISED DATE:
# PURPOSE: Create a function classify_images that uses the classifier function
#          to create the classifier labels and then compares the classifier
#          labels to the pet image labels. This function inputs:
#            -The Image Folder as image_dir within classify_images and function
#             and as in_arg.dir for function call within main.
#            -The results dictionary as results_dic within classify_images
#             function and results for the functin call within main.
#            -The CNN model architecture as model wihtin classify_images function
#             and in_arg.arch for the function call within main.
#           This function uses the extend function to add items to the list
#           that's the 'value' of the results dictionary. You will be adding the
#           classifier label as the item at index 1 of the list and the comparison
#           of the pet and classifier labels as the item at index 2 of the list.
#
##
# Imports classifier function for using CNN to classify images
from classifier import classifier

# TODO 3: Define classify_images function below, specifically replace the None
#       below by the function definition of the classify_images function.
#       Notice that this function doesn't return anything because the
#       results_dic dictionary that is passed into the function is a mutable
#       data type so no return is needed.
#
def classify_images(images_dir, results_dic, model):
    """
    Creates classifier labels with classifier function, compares pet labels to
    the classifier labels, and adds the classifier label and the comparison of
    the labels to the results dictionary using the extend function. Be sure to
    format the classifier labels so that they will match your pet image labels.
    The format will include putting the classifier labels in all lower case
    letters and strip the leading and trailing whitespace characters from them.
    For example, the Classifier function returns = 'Maltese dog, Maltese terrier, Maltese'
    so the classifier label = 'maltese dog, maltese terrier, maltese'.
    Recall that dog names from the classifier function can be a string of dog
    names separated by commas when a particular breed of dog has multiple dog
    names associated with that breed. For example, you will find pet images of
    a 'dalmatian'(pet label) and it will match to the classifier label
    'dalmatian, coach dog, carriage dog' if the classifier function correctly
    classified the pet images of dalmatians.
     PLEASE NOTE: This function uses the classifier() function defined in
     classifier.py within this function. The proper use of this function is
     in test_classifier.py Please refer to this program prior to using the
     classifier() function to classify images within this function
     Parameters:
      images_dir - The (full) path to the folder of images that are to be
                   classified by the classifier function (string)
      results_dic - Results Dictionary with 'key' as image filename and 'value'
                    as a List. Where the list will contain the following items:
                  index 0 = pet image label (string)
                --- where index 1 & index 2 are added by this function ---
                  NEW - index 1 = classifier label (string)
                  NEW - index 2 = 1/0 (int)  where 1 = match between pet image
                    and classifer labels and 0 = no match between labels
      model - Indicates which CNN model architecture will be used by the
              classifier function to classify the pet images,
              values must be either: resnet alexnet vgg (string)
     Returns:
           None - results_dic is mutable data type so no return needed.
    """
    # Loop through every image filename already stored as a key in results_dic
    # (get_pet_labels already put the true pet_label at index 0 for each one).
    # 逐一處理 results_dic 入面每一個圖片檔案 (key)
    for key in results_dic:

        # Run the pretrained CNN model on this image. images_dir + key builds
        # the full path to the actual image file on disk, e.g.
        # 'pet_images/' + 'Beagle_01141.jpg'
        # 將資料夾路徑同檔案名稱組合成完整路徑，交比 classifier() 做圖片辨識
        model_label = classifier(images_dir + key, model)

        # Clean up the classifier's output the same way get_pet_labels cleaned
        # the pet label: lower-case + strip whitespace, so the two strings can
        # be fairly compared.
        # 將分類器回傳嘅結果轉做小寫，同埋去除頭尾空白，方便同 pet_label 比較
        model_label = model_label.lower().strip()

        # Grab the true pet label for this image (created back in
        # get_pet_labels.py and stored at index 0).
        # 攞返呢張圖真正嘅寵物標籤 (index 0)
        truth = results_dic[key][0]

        # Use the "in" operator (not ==) because the classifier label can be a
        # comma-separated string of several synonyms for the same breed, e.g.
        # 'dalmatian, coach dog, carriage dog'. Checking "truth in model_label"
        # catches a match even if truth is only one of several names listed.
        # 用 "in" 而唔係 "==" 嚟比較，因為分類器可能回傳多個同義詞用逗號分隔，
        # 只要真正標籤係當中其中一個字詞就當作 match。
        if truth in model_label:
            # Match! extend() appends both new items (index 1, index 2) onto
            # the existing list for this key in one call.
            # 相符：將分類標籤 (index 1) 同相符標記 1 (index 2) 加入list
            results_dic[key].extend([model_label, 1])
        else:
            # No match: still record the classifier's label, but flag mismatch
            # with 0.
            # 唔相符：都要記低分類標籤，但相符標記用 0
            results_dic[key].extend([model_label, 0])

    # Returns:
    #   None - results_dic is a mutable dictionary, so changes made to it
    #   inside this function (via .extend()) are visible to main() without
    #   needing to return anything.
    # 因為字典 (dict) 係 mutable（可變）嘅資料類型，喺呢個函數入面修改咗，
    # main() 果邊都會即刻見到改動，所以唔需要 return。
