
import math
from operator import itemgetter

points = {
    "A":{"coords":(2,3),"class":"class-1"},
    "B":{"coords":(3,4),"class":"class-1"},
    "C":{"coords":(6,5),"class":"class-2"},
    "D":{"coords":(7,7),"class":"class-2"},
    "E":{"coords":(4,5),"class":"class-1"}
}

P = (5,5)
K = 3
ans = {}

def calculate_distance(x,y):
    data = math.sqrt(((P[0]-x)**2) + ((P[1]-y)**2))
    return data

def check_repeate(dictionary):
    classes = {}
    classes_count={}

    for key,val in dictionary.items():
        classes[key] = points[key]["class"]

    for val in classes.values():
        if val in classes_count:
            classes_count[val]+=1
        else:
            classes_count[val] = 1
    return classes_count

def check_nearest(dictionary):
    for key,value in dictionary.items():
        if value>1:
            return key

for key,value in points.items():
    data = calculate_distance(value["coords"][0],value["coords"][1])
    ans[key]=data
    sorted_dic = (sorted(ans.items(), key=itemgetter(1)))
sorted_dic = dict(sorted_dic[:3])


classes_count = check_repeate(sorted_dic)

nearest = check_nearest(classes_count)

print("The Nearest Using K-NN is:",nearest)