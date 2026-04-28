from ctypes.util import test
import time
import random
from tracemalloc import start 

#Random Sentences 
sentences = ["Lamine Yamal is a talented young footballer who has shown great potential on the field.",
            "FC Barcelona plays its home games at the Camp Nou Stadium, located in Barcelona, Spain.",
            "Raphinha last season was one of the best in his career, but still didn't win BDR.",
            "Even at the age of 38,Lewandowski continues to be one of the best strikers in the world."]

def measure_accuracy(user_input, test_sentence):
    user_words = user_input.split()
    test_words = test_sentence.split()
    correct_words = sum(1 for u, t in zip(user_words, test_words) if u == t)
    accuracy = (correct_words / len(test_words)) * 100
    return accuracy

def typing_test():
    test_sentence = random.choice(sentences)
    print("Type the following sentence as fast as you can:")
    print(test_sentence)
    input("\nPress Enter to START...")  # extra control (optional)
    start_time = time.time()
    user_input = input()
    end_time = time.time()
    time_taken = end_time - start_time
    accuracy = measure_accuracy(user_input, test_sentence)
    

    print ("Results:")
    print(f"Time taken: {time_taken:.2f} seconds")
    print("Words typed: ", len(test_sentence.split()))
    print(f"Typing speed: {len(test_sentence.split()) / (time_taken / 60):.2f} words per minute")
    print(f"Accuracy: {accuracy:.2f}%")
        
if __name__ == "__main__":
    typing_test()

    