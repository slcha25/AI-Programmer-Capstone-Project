#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/calculates_results_stats.py
#
# PROGRAMMER: Sok Leng Chan
# DATE CREATED: 08/30/2026
# REVISED DATE:
# PURPOSE: Create a function calculates_results_stats that calculates the
#          statistics of the results of the programrun using the classifier's model
#          architecture to classify the images. This function will use the
#          results in the results dictionary to calculate these statistics.
#          This function will then put the results statistics in a dictionary
#          (results_stats_dic) that's created and returned by this function.
#          This will allow the user of the program to determine the 'best'
#          model for classifying the images. The statistics that are calculated
#          will be counts and percentages. Please see "Intro to Python - Project
#          classifying Images - xx Calculating Results" for details on the
#          how to calculate the counts and percentages for this function.
#         This function inputs:
#            -The results dictionary as results_dic within calculates_results_stats
#             function and results for the function call within main.
#         This function creates and returns the Results Statistics Dictionary -
#          results_stats_dic. This dictionary contains the results statistics
#          (either a percentage or a count) where the key is the statistic's
#           name (starting with 'pct' for percentage or 'n' for count) and value
#          is the statistic's value.  This dictionary should contain the
#          following keys:
#            n_images - number of images
#            n_dogs_img - number of dog images
#            n_notdogs_img - number of NON-dog images
#            n_match - number of matches between pet & classifier labels
#            n_correct_dogs - number of correctly classified dog images
#            n_correct_notdogs - number of correctly classified NON-dog images
#            n_correct_breed - number of correctly classified dog breeds
#            pct_match - percentage of correct matches
#            pct_correct_dogs - percentage of correctly classified dogs
#            pct_correct_breed - percentage of correctly classified dog breeds
#            pct_correct_notdogs - percentage of correctly classified NON-dogs
#
##
# TODO 5: Define calculates_results_stats function below, please be certain to replace None
#       in the return statement with the results_stats_dic dictionary that you create
#       with this function
#
def calculates_results_stats(results_dic):
    """
    Calculates statistics of the results of the program run using classifier's model
    architecture to classifying pet images. Then puts the results statistics in a
    dictionary (results_stats_dic) so that it's returned for printing as to help
    the user to determine the 'best' model for classifying images. Note that
    the statistics calculated as the results are either percentages or counts.
    Parameters:
      results_dic - Dictionary with key as image filename and value as a List
             (index)idx 0 = pet image label (string)
                    idx 1 = classifier label (string)
                    idx 2 = 1/0 (int)  where 1 = match between pet image and
                            classifer labels and 0 = no match between labels
                    idx 3 = 1/0 (int)  where 1 = pet image 'is-a' dog and
                            0 = pet Image 'is-NOT-a' dog.
                    idx 4 = 1/0 (int)  where 1 = Classifier classifies image
                            'as-a' dog and 0 = Classifier classifies image
                            'as-NOT-a' dog.
    Returns:
     results_stats_dic - Dictionary that contains the results statistics (either
                    a percentage or a count) where the key is the statistic's
                     name (starting with 'pct' for percentage or 'n' for count)
                     and the value is the statistic's value. See comments above
                     and the previous topic Calculating Results in the class for details
                     on how to calculate the counts and statistics.
    """
    # Create the results_stats_dic dictionary first (as the first line of the
    # function) because it's a mutable object -- we build it up as we go and
    # return it as the last line, per the "Mutable Data Types and Functions"
    # lesson.
    # 先建立 results_stats_dic 呢個字典（可變物件），跟住喺函數入面逐步填入數值，
    # 最後先 return。
    results_stats_dic = dict()

    # Initialize all the raw counts to zero before looping through results_dic.
    # 喺循環之前，將所有計數初始化做 0
    n_dogs_img = 0        # B: number of dog images (pet label is a dog)
    n_match = 0            # Y (optional): number of label matches, dog or not
    n_correct_dogs = 0     # A: correctly classified dog images (both say dog)
    n_correct_notdogs = 0  # C: correctly classified non-dog images (both say not-dog)
    n_correct_breed = 0    # E: correct breed matches (pet is dog AND labels match)

    # Loop once through every image in results_dic, incrementing the counters
    # above whenever the corresponding condition is met.
    # 逐一檢查每張圖片，符合條件就將對應嘅計數 +1
    for key in results_dic:

        # --- Optional: overall label match count (Y), regardless of dog or not ---
        # index 2 == 1 means pet_label and classifier_label matched exactly
        if results_dic[key][2] == 1:
            n_match += 1

        # --- Pet label IS a dog (index 3 == 1) ---
        if results_dic[key][3] == 1:
            n_dogs_img += 1

            # Correct breed: pet is a dog AND the labels matched (index 2 == 1)
            # 品種分類正確：寵物係狗，而且標籤完全相符
            if results_dic[key][2] == 1:
                n_correct_breed += 1

            # Correct dog identification: BOTH pet label and classifier label
            # say "dog" (index 3 == 1 and index 4 == 1), regardless of breed.
            # 正確判斷做狗：寵物標籤同分類標籤都話係狗 (唔理品種岩唔岩)
            if results_dic[key][4] == 1:
                n_correct_dogs += 1

        # --- Pet label is NOT a dog (index 3 == 0) ---
        else:
            # Correct non-dog identification: classifier also says "not a dog"
            # 正確判斷做非狗：分類器都話唔係狗
            if results_dic[key][4] == 0:
                n_correct_notdogs += 1

    # Total number of images = length of the results dictionary (one entry
    # per image filename).
    # 圖片總數 = results_dic 嘅長度
    n_images = len(results_dic)

    # Number of NOT-a-dog images = total - dog images
    # 唔係狗嘅圖片數量 = 總數 - 狗嘅數量
    n_notdogs_img = n_images - n_dogs_img

    # Store all the raw counts first
    # 先儲存所有原始計數
    results_stats_dic['n_images'] = n_images
    results_stats_dic['n_dogs_img'] = n_dogs_img
    results_stats_dic['n_notdogs_img'] = n_notdogs_img
    results_stats_dic['n_match'] = n_match
    results_stats_dic['n_correct_dogs'] = n_correct_dogs
    results_stats_dic['n_correct_notdogs'] = n_correct_notdogs
    results_stats_dic['n_correct_breed'] = n_correct_breed

    # Now calculate the percentages from the counts above.
    # 而家用返上面嘅計數，計返百分比

    # % of correctly matched labels overall (optional stat)
    results_stats_dic['pct_match'] = (n_match / n_images) * 100.0

    # % of dog images correctly identified as dogs: A / B * 100
    # % of dog images with the breed correctly classified: E / B * 100
    # Guard against division-by-zero when n_dogs_img is 0. This happens in
    # practice on the small "uploaded_images" test set: if your dog photo is
    # literally named "Dog_01.jpg" (as the instructions ask), the pet label
    # extracted from the filename is just the generic word "dog" -- and
    # "dog" itself is NOT one of the specific breed names listed inside
    # dognames.txt (e.g. 'chihuahua', 'beagle'). So that image never gets
    # flagged as pet_label_is_dog, n_dogs_img stays 0, and dividing by it
    # would crash the whole program.
    # 保護除以零：如果上傳圖片嘅狗相檔案名淨係叫 "Dog_01.jpg"（跟足instructions），
    # 抽出嚟嘅pet label就淨係 "dog" 呢個generic字，而 dognames.txt 入面淨係得
    # 具體品種名(例如 chihuahua、beagle)，冇「dog」呢個字，所以呢張相唔會被
    # 認做「pet label is-a-dog」，令 n_dogs_img 停留喺 0，導致除法爆錯。
    if n_dogs_img > 0:
        results_stats_dic['pct_correct_dogs'] = (
            n_correct_dogs / n_dogs_img
        ) * 100.0
        results_stats_dic['pct_correct_breed'] = (
            n_correct_breed / n_dogs_img
        ) * 100.0
    else:
        results_stats_dic['pct_correct_dogs'] = 0.0
        results_stats_dic['pct_correct_breed'] = 0.0

    # % of non-dog images correctly identified as NOT dogs: C / D * 100
    # Important: guard against division-by-zero when there happen to be
    # zero "not-a-dog" images in the dataset (n_notdogs_img == 0).
    # 重要：如果冇「非狗」圖片 (D=0)，就唔可以除以零，要設做 0
    if n_notdogs_img > 0:
        results_stats_dic['pct_correct_notdogs'] = (
            n_correct_notdogs / n_notdogs_img
        ) * 100.0
    else:
        results_stats_dic['pct_correct_notdogs'] = 0.0

    # Replace None with the results_stats_dic dictionary that you created with
    # this function
    return results_stats_dic
