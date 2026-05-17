def display_info(**details):
    for key, value in details.items():
        print(f"{key}: {value}")
display_info(price=10,name="arun",age=20,city="China")