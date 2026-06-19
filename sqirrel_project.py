
import pandas

data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
fur_color = data["Primary Fur Color"]
gray = 0
cinnamon = 0
black = 0
color= []
for color in fur_color:
    if color == "Gray":
        gray += 1
    elif color == "Cinnamon":
        # color.append(color)
        cinnamon += 1
    elif color == "Black":
        # color.append(color)
        black += 1
# print(grey,cinnamon,black)
data_dict = {"fur color":["gray","cinnamon","black"],"count":[grey, cinnamon, black]}
# print(data_dict)
data = pandas.DataFrame(data_dict)
data.to_csv("squirrel_project.csv")
