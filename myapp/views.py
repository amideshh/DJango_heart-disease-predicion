from django.shortcuts import render
import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from imblearn.over_sampling import SMOTE
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import io
import base64
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.metrics import confusion_matrix
# Create your views here.

def heart(request):
    return render(request, "heart.html")
     

def heart_prediction(request):
    Age=request.POST['Age']
    Sex=request.POST['Sex']
    ChestPain=request.POST['ChestPain']
    RestBP=request.POST['RestBP']
    Chol=request.POST['Chol']
    Fbs=request.POST['Fbs']
    RestECG=request.POST['RestECG']
    MaxHR=request.POST['MaxHR']
    ExAng=request.POST['ExAng']
    Oldpeak=request.POST['Oldpeak']
    Slope=request.POST['Slope']
    Ca=request.POST['Ca']
    Thal=request.POST['Thal']

    print(request.POST)
   

    x=[]
    y=[]
    ChestPaine=[]
    Thale=[]
    AHD=[]
    i=0
    with open (r"D:\AI\CSV_File\Heart.csv") as file:
        file= csv.reader(file)
        for lines in file:
        
            if i!=0:
                  a=[]

                #a.append(lines[0])
                  a.append(lines[1])
                  a.append(lines[2])
                  if lines[3] not in ChestPaine:
                    ChestPaine.append(lines[3])
                  a.append(ChestPaine.index(lines[3]))

                  a+=lines[4:13]  

                  if lines[13] not in Thale:
                    Thale.append(lines[13])
                  a.append(Thale.index(lines[13]))  
                
                  if lines[14] not in AHD:
                    AHD.append(lines[14])
                  y.append(AHD.index(lines[14]))   
                  x.append(a)
            i+=1
 
    x=np.array(x,dtype=float)
    y=np.array(y,dtype=float)   
    print(x,"yyyyyyyy")
    print(y,"ttttttttt")
    print(ChestPaine,"************************")
    print(Thale,"@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
    print(AHD,"$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$")


    X_train, X_test, y_train, y_test = train_test_split (x, y, test_size=0.2) 
    # classes = ['0.0','1.0']
    # metrics = ['precision', 'recall', 'f1-score']

    cla=DecisionTreeClassifier()
    cla.fit(X_train,y_train)
    y_pred1=cla.predict(X_test)
    print(y_pred1,"yyyyyyyyyyyy")
    print(y_test,"ttttttttttttttttttt")
    from sklearn.metrics import accuracy_score
    print(accuracy_score(y_test, y_pred1))
    accuracy=(accuracy_score(y_test, y_pred1))
    
    report = classification_report(y_test, y_pred1, output_dict=True)
    report_table = pd.DataFrame(report).transpose().round(2).to_html(classes="table table-bordered table-striped")
  

    

    from joblib import dump, load
    dump(cla, 'DecisionTreeClassifier1.joblib')

    from joblib import dump, load
    loaded_model = load('DecisionTreeClassifier1.joblib')
    X=[]
    


    a = []

    a.append(Age)
    a.append(Sex)
    a.append(ChestPain)
    a.append(RestBP)
    a.append(Chol)
    a.append(Fbs)
    a.append(RestECG)
    a.append(MaxHR)
    a.append(ExAng)
    a.append(Oldpeak)
    a.append(Slope)
    a.append(Ca)
    a.append(Thal)
    X.append(a)
    from joblib import dump, load
    loaded_model = load('DecisionTreeClassifier1.joblib')

    predict=loaded_model.predict(X)
    print(predict,"rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr")
    pred=predict[0]
    print(pred,'preddd')
    accuracy=(accuracy_score(y_test, y_pred1))
    accu=100*accuracy
    print(accu,"kkkkkkkkkkkkkkkkkkkkkk")
    print(report,"LLLLLLLLLLLLLLLLLLLLLLLLLLLLL")
    matrix = confusion_matrix(y_test, y_pred1)
    print(matrix,"PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP")
    matrix = pd.DataFrame(matrix).transpose().round(2).to_html(classes="table table-bordered table-striped")
    disp = ConfusionMatrixDisplay(confusion_matrix=matrix, display_labels=['Heart Disease Detected','No Heart Disease'])
    print(disp,"tttttttttttttttttttttttttttt")

   

    cm = confusion_matrix(y_test, y_pred1)

    disp = ConfusionMatrixDisplay(confusion_matrix=cm)

    fig, ax = plt.subplots()
    disp.plot(ax=ax)

    # Save plot to memory
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)

    image_png = buffer.getvalue()
    buffer.close()

    graph = base64.b64encode(image_png)
    graph = graph.decode('utf-8')
    



   
    return render(request, "output.html", {
        "data": pred,
        "da": accu,
        "report": report_table,
        "matrix": matrix,
        "confusion_matrix": graph
        
    })
    # return render(request,"output.html",{'data':pred,'da':accu,"report":report})


   





  




