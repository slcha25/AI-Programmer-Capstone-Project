#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/print_results.py
#
# PROGRAMMER: Sok Leng Chan
# DATE CREATED: 08/30/2026
# REVISED DATE:
# PURPOSE: Create a function print_results that prints the results statistics
#          from the results statistics dictionary (results_stats_dic). It
#          should also allow the user to be able to print out cases of misclassified
#          dogs and cases of misclassified breeds of dog using the Results
#          dictionary (results_dic).
#         This function inputs:
#            -The results dictionary as results_dic within print_results
#             function and results for the function call within main.
#            -The results statistics dictionary as results_stats_dic within
#             print_results function and results_stats for the function call within main.
#            -The CNN model architecture as model wihtin print_results function
#             and in_arg.arch for the function call within main.
#            -Prints Incorrectly Classified Dogs as print_incorrect_dogs within
#             print_results function and set as either boolean value True or
#             False in the function call within main (defaults to False)
#            -Prints Incorrectly Classified Breeds as print_incorrect_breed within
#             print_results function and set as either boolean value True or
#             False in the function call within main (defaults to False)
#         This function does not output anything other than printing a summary
#         of the final results.
##
# TODO 6: Define print_results function below, specifically replace the None
#       below by the function definition of the print_results function.
#       Notice that this function doesn't to return anything because it
#       prints a summary of the results using results_dic and results_stats_dic
#
def print_results(results_dic, results_stats_dic, model,
                  print_incorrect_dogs = False, print_incorrect_breed = False):
    """
    Prints summary results on the classification and then prints incorrectly
    classified dogs and incorrectly classified dog breeds if user indicates
    they want those printouts (use non-default values)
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
      results_stats_dic - Dictionary that contains the results statistics (either
                   a  percentage or a count) where the key is the statistic's
                     name (starting with 'pct' for percentage or 'n' for count)
                     and the value is the statistic's value
      model - Indicates which CNN model architecture will be used by the
              classifier function to classify the pet images,
              values must be either: resnet alexnet vgg (string)
      print_incorrect_dogs - True prints incorrectly classified dog images and
                             False doesn't print anything(default) (bool)
      print_incorrect_breed - True prints incorrectly classified dog breeds and
                              False doesn't print anything(default) (bool)
    Returns:
           None - simply printing results.
    """
    # First line of output: which CNN model architecture was used for this run.
    # .upper() just makes it stand out more clearly in the console.
    # 首先列印呢次run用緊邊個 CNN 模型
    print("\n\n*** Results Summary for CNN Model Architecture", model.upper(),
          "***")

    # Print the overall counts -- these are identical no matter which model
    # was used, since they only depend on how many images/dogs/not-dogs exist.
    # 列印總數 (呢啲數字唔理用邊個模型都係一樣，淨係睇圖片本身)
    print("%20s: %3d" % ('N Images', results_stats_dic['n_images']))
    print("%20s: %3d" % ('N Dog Images', results_stats_dic['n_dogs_img']))
    print("%20s: %3d" % ('N Not-Dog Images', results_stats_dic['n_notdogs_img']))

    # Loop through every key in results_stats_dic and print out only the
    # percentage stats -- i.e. keys that start with the letter "p" (our
    # naming convention was pct_...). This is why using a shared prefix for
    # all percentage stats in calculates_results_stats.py makes this loop easy.
    # 遍歷 results_stats_dic，只列印以 "p" 開頭 (pct_...) 嘅百分比統計數據
    print(" ")
    for key in results_stats_dic:
        if key[0] == "p":
            print("%20s: %5.1f" % (key, results_stats_dic[key]))

    # --- Optionally print misclassified DOGS ---
    # Only bother checking/printing if the caller asked for it (print_incorrect_dogs
    # is True) AND there actually were some dog misclassifications to show.
    # We detect "some misclassification happened" by checking whether
    # (correctly classified dogs + correctly classified not-dogs) is less
    # than the total image count -- if they added up to the total, every
    # image's dog/not-dog status was called correctly.
    # 只有當使用者要求 (print_incorrect_dogs=True) 而且真係有錯誤分類，先會列印
    if (print_incorrect_dogs and
            (results_stats_dic['n_correct_dogs'] +
             results_stats_dic['n_correct_notdogs'] !=
             results_stats_dic['n_images'])):

        print("\nINCORRECT Dog/NOT Dog Assignments:")

        # Walk through every image and print the ones where the pet label and
        # classifier label DISAGREE on dog-vs-not-dog. Because index 3 and
        # index 4 are each either 0 or 1, if they disagree the sum of the two
        # is exactly 1 (0+1 or 1+0); if they agree, the sum is 0 or 2.
        # 用 index 3 + index 4 嘅總和嚟判斷：等於 1 就代表兩個標籤意見唔一致
        for key in results_dic:
            if sum(results_dic[key][3:]) == 1:
                print("Real: %-26s   Classifier: %-30s" %
                      (results_dic[key][0], results_dic[key][1]))

    # --- Optionally print misclassified BREEDS ---
    # Similarly, only print if requested AND breed mismatches occurred.
    # "Correct dogs" (both agree it's a dog) not equal to "correct breed"
    # (labels matched exactly) means at least one dog had its breed guessed
    # wrong.
    # 只有當使用者要求，而且「判斷做狗嘅數量」同「品種完全啱嘅數量」唔一致，先列印
    if (print_incorrect_breed and
            (results_stats_dic['n_correct_dogs'] !=
             results_stats_dic['n_correct_breed'])):

        print("\nINCORRECT Dog Breed Assignments:")

        # A breed misclassification means: both labels agree the image IS a
        # dog (sum(index[3:]) == 2, i.e. index3==1 and index4==1) but the
        # labels themselves didn't match word-for-word (index 2 == 0).
        # 品種錯誤分類：兩個標籤都話係狗 (sum==2)，但標籤內容其實對唔上 (index2==0)
        for key in results_dic:
            if (sum(results_dic[key][3:]) == 2 and
                    results_dic[key][2] == 0):
                print("Real: %-26s   Classifier: %-30s" %
                      (results_dic[key][0], results_dic[key][1]))
