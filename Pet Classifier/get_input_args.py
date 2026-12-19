#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/get_input_args.py
#
# PROGRAMMER: Sok Leng Chan
# DATE CREATED: 08/30/2026
# REVISED DATE:
# PURPOSE: Create a function that retrieves the following 3 command line inputs
#          from the user using the Argparse Python module. If the user fails to
#          provide some or all of the 3 inputs, then the default values are
#          used for the missing inputs. Command Line Arguments:
#     1. Image Folder as --dir with default value 'pet_images'
#     2. CNN Model Architecture as --arch with default value 'vgg'
#     3. Text File with Dog Names as --dogfile with default value 'dognames.txt'
#
##
# Imports python modules
import argparse

# TODO 1: Define get_input_args function below please be certain to replace None
#       in the return statement with parser.parse_args() parsed argument
#       collection that you created with this function
#
def get_input_args():
    """
    Retrieves and parses the 3 command line arguments provided by the user when
    they run the program from a terminal window. This function uses Python's
    argparse module to created and defined these 3 command line arguments. If
    the user fails to provide some or all of the 3 arguments, then the default
    values are used for the missing arguments.
    Command Line Arguments:
      1. Image Folder as --dir with default value 'pet_images'
      2. CNN Model Architecture as --arch with default value 'vgg'
      3. Text File with Dog Names as --dogfile with default value 'dognames.txt'
    This function returns these arguments as an ArgumentParser object.
    Parameters:
     None - simply using argparse module to create & store command line arguments
    Returns:
     parse_args() -data structure that stores the command line arguments object
    """
    # Create Parse using ArgumentParser.
    # This "parser" object is what we attach each command line option to below.
    # 建立一個 ArgumentParser 物件，之後每一個命令列參數都會加到這個 parser 上面。
    parser = argparse.ArgumentParser(
        description="Classify pet images using a pretrained CNN model."
    )

    # Create 3 command line arguments as mentioned above using add_argument()
    # from the ArgumentParser method.

    # Argument 1: --dir -> path to the folder that holds the pet images.
    # 參數一：--dir，圖片資料夾的路徑，預設是 'pet_images/'
    parser.add_argument('--dir', type=str, default='pet_images/',
                         help='path to the folder of pet images')

    # Argument 2: --arch -> which pretrained CNN model architecture to use
    # (resnet, alexnet, or vgg). These names must match the keys used inside
    # classifier.py's "models" dictionary.
    # 參數二：--arch，選擇使用邊一個 CNN 模型 (resnet / alexnet / vgg)，預設是 'vgg'
    parser.add_argument('--arch', type=str, default='vgg',
                         help='CNN model architecture to use: resnet, alexnet, or vgg')

    # Argument 3: --dogfile -> text file containing the master list of valid
    # dog breed names, used later to decide "is this label a dog or not".
    # 參數三：--dogfile，包含所有合法狗品種名稱嘅文字檔，預設是 'dognames.txt'
    parser.add_argument('--dogfile', type=str, default='dognames.txt',
                         help='text file that contains all valid dog names')

    # Replace None with parser.parse_args() parsed argument collection that
    # you created with this function.
    # parse_args() reads whatever was typed in the terminal (or falls back to
    # the defaults above) and returns them bundled into one object, e.g.
    # in_arg.dir, in_arg.arch, in_arg.dogfile
    # 呼叫 parse_args() 讀取使用者輸入嘅命令列參數（冇輸入就用預設值），
    # 然後將三個參數包成一個物件回傳。
    return parser.parse_args()
