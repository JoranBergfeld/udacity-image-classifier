#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/print_results.py
#                                                                             
# PROGRAMMER: 
# DATE CREATED:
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
    print("\n\n🐾 *** Results Summary for CNN Model Architecture: {} *** 🧾".format(model.upper()))
    print("  {:28}: {:3d}".format("N Images", results_stats_dic.get('n_images', 0)))
    print("  {:28}: {:3d}".format("N Dog Images", results_stats_dic.get('n_dogs_img', 0)))
    print("  {:28}: {:3d}".format("N Not-Dog Images", results_stats_dic.get('n_notdogs_img', 0)))
    print("  {:28}: {:3d}".format("N Label Matches", results_stats_dic.get('n_match', 0)))
    print("  {:28}: {:3d}".format("N Correct Dog Images", results_stats_dic.get('n_correct_dogs', 0)))
    print("  {:28}: {:3d}".format("N Correct Breed", results_stats_dic.get('n_correct_breed', 0)))

    print("\n📊 Percentages:")
    pct_keys = sorted([k for k in results_stats_dic.keys() if str(k).lower().startswith('pct') or str(k).lower().startswith('p')])
    if not pct_keys:
        pct_keys = sorted([k for k in results_stats_dic.keys() if isinstance(results_stats_dic[k], float)])
    for key in pct_keys:
        try:
            value = results_stats_dic[key]
            label = key
            if label.startswith('pct_'):
                label = label.replace('pct_', '').replace('_', ' ').title()
            elif label.startswith('pct'):
                label = label.replace('pct', '').replace('_', ' ').strip().title()
            print("  {:25}: {:6.1f}%".format(label, float(value)))
        except Exception:
            print("  {:25}: {}".format(str(key), str(results_stats_dic[key])))

    n_images = results_stats_dic.get('n_images', 0)
    n_correct_dogs = results_stats_dic.get('n_correct_dogs', 0)
    n_correct_notdogs = results_stats_dic.get('n_correct_notdogs', 0)

    if print_incorrect_dogs and ((n_correct_dogs + n_correct_notdogs) != n_images):
        print("\n❌ INCORRECT Dog/NOT-Dog Assignments:")
        for filename, data in results_dic.items():
            pet_label = data[0]
            classifier_label = data[1]
            pet_is_dog = data[3]
            classifier_is_dog = data[4]
            if pet_is_dog != classifier_is_dog:
                print("  File: {:<30}  Real: {:<26}  Classifier: {:<30}".format(filename, pet_label, classifier_label))

    if print_incorrect_breed and (results_stats_dic.get('n_correct_dogs', 0) != results_stats_dic.get('n_correct_breed', 0)):
        print("\n🐶❌ INCORRECT Dog Breed Assignments:")
        for filename, data in results_dic.items():
            pet_label = data[0]
            classifier_label = data[1]
            is_match = data[2]
            pet_is_dog = data[3]
            classifier_is_dog = data[4]
            if (pet_is_dog == 1 and classifier_is_dog == 1) and is_match == 0:
                print("  File: {:<30}  Real: {:<26}  Classifier: {:<30}".format(filename, pet_label, classifier_label))
    None
                
