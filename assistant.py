RULES={'wifi':'Check airplane mode, adapter status and router connectivity.','slow':'Check CPU, RAM and disk usage in Task Manager.','backup':'Keep a separate backup and test restoring files.','printer':'Check power, cable or Wi-Fi and print queue.'}
while True:
    try: q=input('IT support (exit to quit): ').lower().strip()
    except (EOFError,KeyboardInterrupt): break
    if q=='exit': break
    print(next((v for k,v in RULES.items() if k in q),'Collect the error message and consult official documentation.'))
