import json

def load_data():
    try:
        with open('youtube.txt' , 'r') as file:
            return json.load(file) 
    except FileNotFoundError:
        return []
    finally:
        pass
    

def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file)         

def list_all_videos(videos):
    print("\n")
    print("*" * 70)
    for index, vedio in enumerate(videos, start = 1):
        print(f"{index}.Name : {vedio['name']}, Duration: {vedio['time']}")
        print("\n")
        print("*" * 70)

def Add_videos(videos):
    name = input("enter vedio name: ")
    time = input("enter vedio time: ")
    videos.append({'name' : name, 'time' : time})
    save_data_helper(videos)

def  update_videos(videos):
    list_all_videos(videos)
    index = int(input("Enter the vedio number to update"))
    if 1<= index <= len(videos):
        name = input("Enter the new vedio name")
        time = input("Enter the new vedio time")
        videos[index-1] = {'name' : name , 'time' : time}
        save_data_helper(videos)
    else:
        print("Invalid index selected") 

def delete_vedios(vedios):
    list_all_videos(vedios)
    index = int(input("Enter the vedio number to update"))
    if 1<= index <= len(vedios):
        del vedios[index-1]
        save_data_helper(vedios)
    else:
        print("Invalid choice")
        

def main():
    
    videos = load_data()
    while True:
        print("\n Youtube Manager |  Choose an option ")
        print("1. List all youtube vedios")
        print("2. Add a youtube vedios")
        print("3. Update a youtuve vedio")
        print("4. Delete a youtube vedio")
        print("5. Exit the app")
        choice = input("Enter your choice")
        print(videos)
        
        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                Add_videos(videos)
            case '3':
                update_videos(videos)
            case '4':
                delete_vedios(videos)
            case '5':
                break
            case _:
                print("Invalid choice")
                

if __name__ == "__main__":
    main()  
            
        