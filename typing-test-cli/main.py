from utils import get_text, calculate_results, save_result
import time

def typing_test():
    print("Welcome to typing test")
    print("Type the test exactly as shown.\n")

    text = get_text()
    print("Your sentence:")
    print(f'{text}\n')
    input('Press Enter when you are ready... ')

    start_time = time.time()
    typed = input("\nStart Typing: ")
    end_time = time.time()

    wpm, accuracy, total_time = calculate_results(text, typed, start_time, end_time)

    print(f'\n results:')
    print(f'Time taken: {total_time} seconds')
    print(f'Words per minute: {wpm}')
    print(f'Accuracy: {accuracy}%')

    save_result({
        "sentence": text,
        "typed": typed,
        "time": total_time,
        "wpm": wpm,
        "accuracy": accuracy
    })
    print("/n result saved successfully!")

def main():
    typing_test()

if __name__ == "__main__":
    main()        
