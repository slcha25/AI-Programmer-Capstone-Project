#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/adjust_results4_isadog.py
#
# PROGRAMMER: Sok Leng Chan
# DATE CREATED: 08/30/2026
# REVISED DATE:
# PURPOSE: Create a function adjust_results4_isadog that adjusts the results
#          dictionary to indicate whether or not the pet image label is of-a-dog,
#          and to indicate whether or not the classifier image label is of-a-dog.
#          All dog labels from both the pet images and the classifier function
#          will be found in the dognames.txt file. We recommend reading all the
#          dog names in dognames.txt into a dictionary where the 'key' is the
#          dog name (from dognames.txt) and the 'value' is one. If a label is
#          found to exist within this dictionary of dog names then the label
#          is of-a-dog, otherwise the label isn't of a dog. Alternatively one
#          could also read all the dog names into a list and then if the label
#          is found to exist within this list - the label is of-a-dog, otherwise
#          the label isn't of a dog.
#         This function inputs:
#            -The results dictionary as results_dic within adjust_results4_isadog
#             function and results for the function call within main.
#            -The text file with dog names as dogfile within adjust_results4_isadog
#             function and in_arg.dogfile for the function call within main.
#           This function uses the extend function to add items to the list
#           that's the 'value' of the results dictionary. You will be adding the
#           whether or not the pet image label is of-a-dog as the item at index
#           3 of the list and whether or not the classifier label is of-a-dog as
#           the item at index 4 of the list. Note we recommend setting the values
#           at indices 3 & 4 to 1 when the label is of-a-dog and to 0 when the
#           label isn't a dog.
#
##
# TODO 4: Define adjust_results4_isadog function below, specifically replace the None
#       below by the function definition of the adjust_results4_isadog function.
#       Notice that this function doesn't return anything because the
#       results_dic dictionary that is passed into the function is a mutable
#       data type so no return is needed.
#
def adjust_results4_isadog(results_dic, dogfile):
    """
    Adjusts the results dictionary to determine if classifier correctly
    classified images 'as a dog' or 'not a dog' especially when not a match.
    Demonstrates if model architecture correctly classifies dog images even if
    it gets dog breed wrong (not a match).
    Parameters:
      results_dic - Dictionary with 'key' as image filename and 'value' as a
                    List. Where the list will contain the following items:
                  index 0 = pet image label (string)
                  index 1 = classifier label (string)
                  index 2 = 1/0 (int)  where 1 = match between pet image
                    and classifer labels and 0 = no match between labels
                ------ where index 3 & index 4 are added by this function -----
                 NEW - index 3 = 1/0 (int)  where 1 = pet image 'is-a' dog and
                            0 = pet Image 'is-NOT-a' dog.
                 NEW - index 4 = 1/0 (int)  where 1 = Classifier classifies image
                            'as-a' dog and 0 = Classifier classifies image
                            'as-NOT-a' dog.
     dogfile - A text file that contains names of all dogs from the classifier
               function and dog names from the pet image files. This file has
               one dog name per line dog names are all in lowercase with
               spaces separating the distinct words of the dog name. Dog names
               from the classifier function can be a string of dog names separated
               by commas when a particular breed of dog has multiple dog names
               associated with that breed (ex. maltese dog, maltese terrier,
               maltese) (string - indicates text file's filename)
    Returns:
           None - results_dic is mutable data type so no return needed.
    """
    # Step 1: Read every line of dognames.txt into a lookup dictionary.
    # Using a dict (instead of a list) makes the "is this a dog name?" check
    # in Step 2 an O(1) lookup instead of scanning a list every time.
    # 第一步：將 dognames.txt 每一行讀入一個字典，方便之後快速查詢
    dognames_dic = dict()

    # Open the dog names file for reading
    # 打開 dogfile 準備讀取
    with open(dogfile, "r") as infile:

        # Loop through every line in the dog names file
        # 逐行讀取檔案入面嘅狗名
        line = infile.readline()
        while line != "":

            # Remove the trailing newline character ('\n') from the end of
            # the line so it matches the cleaned-up labels we compare against.
            # 去除行尾嘅換行符號 ('\n')
            line = line.rstrip()

            # Only add it if it's not already a key -- avoids duplicate work,
            # though duplicates in the source file wouldn't break anything
            # since dict keys are unique anyway.
            # 如果呢個狗名未加入字典，先加入 (value 淨係用 1 做標記)
            if line not in dognames_dic:
                dognames_dic[line] = 1

            # Read the next line, ready for the next loop iteration
            line = infile.readline()

    # Step 2: Go through every image in results_dic and decide, for both the
    # true pet label (index 0) and the classifier's label (index 1), whether
    # that label is a dog name -- simply by checking dictionary membership.
    # 第二步：對每張圖片，分別檢查「寵物標籤」同「分類器標籤」是否為狗名
    for key in results_dic:

        pet_label = results_dic[key][0]
        classifier_label = results_dic[key][1]

        # Case A: the true pet label is a dog
        # 情況 A：真正嘅寵物標籤本身就係一隻狗
        if pet_label in dognames_dic:

            # A1: classifier also thinks it's a dog -> both flagged as dog (1,1)
            # A1：分類器都判斷做狗 -> 兩個都標記做 1
            if classifier_label in dognames_dic:
                results_dic[key].extend([1, 1])

            # A2: classifier thinks it's NOT a dog -> pet=dog(1), classifier=not(0)
            # A2：分類器判斷唔係狗 -> 寵物標籤 1，分類標籤 0
            else:
                results_dic[key].extend([1, 0])

        # Case B: the true pet label is NOT a dog
        # 情況 B：真正嘅寵物標籤根本就唔係狗
        else:

            # B1: classifier (wrongly) thinks it IS a dog -> pet=not(0), classifier=dog(1)
            # B1：分類器誤判做狗 -> 寵物標籤 0，分類標籤 1
            if classifier_label in dognames_dic:
                results_dic[key].extend([0, 1])

            # B2: classifier correctly says NOT a dog -> both flagged not-dog (0,0)
            # B2：分類器都判斷唔係狗 -> 兩個都標記做 0
            else:
                results_dic[key].extend([0, 0])

    # Returns:
    #   None - results_dic is mutable, so the .extend() calls above already
    #   updated the dictionary that main() is holding a reference to.
    # 因為 results_dic 係 mutable，上面用 .extend() 改動咗，main() 嗰邊會直接見到，
    # 唔需要 return。
