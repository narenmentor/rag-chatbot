from rag import ask  # import our ask() function from rag.py

print('BrewBuddy Assistant ready. Type exit to quit.')  # welcome message
while True:  # keep chatting until the user quits
    question = input('\nYou: ')  # wait for the user to type a question
    if question.lower() == 'exit':  # if the user typed exit
        break  # leave the loop and end the program
    answer, sources = ask(question)  # run the full RAG pipeline
    print(f'\nBot: {answer}')  # show the answer
    print(f'Sources: {set(sources)}')  # show which files the answer was based on