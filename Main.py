import tkinter as tk
from tkinter import Toplevel, messagebox
from subprocess import call
import pandas as pd
import os
import threading
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix, precision_recall_curve, roc_curve, auc
from joblib import dump
from PIL import Image, ImageTk

# Main window setup
root = tk.Tk()
root.title("Fake Instagram Profile Prediction Using Machine Learning")
root.configure(background="purple")
w, h = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry(f"{w}x{h}+0+0")

# Load and set background image
try:
    image = Image.open(r"D:\Computer\Desktop\BE Project\Machine-Learning.jpg").resize((w, h))
    background_image = ImageTk.PhotoImage(image)

    # Use Canvas for better control
    canvas = tk.Canvas(root, width=w, height=h)
    canvas.pack(fill="both", expand=True)
    canvas.create_image(0, 0, image=background_image, anchor="nw")
except Exception as e:
    messagebox.showerror("Error", f"Failed to load background image: {e}")

lbl = tk.Label(root, text="Fake Instagram Profile Prediction Using Machine Learning", 
               font=('times', 35, 'bold'), height=1, width=62, bg="#001f3f", fg="cyan")
lbl.place(x=0, y=0)

# Dataset path
dataset_path = "D:\Computer\Desktop\BE Project\insta_test.csv"

def plot_graphs(y_test, y_pred, model, model_name, x_train):
    """Function to generate model evaluation plots."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=axes[0, 0])
    axes[0, 0].set_title("Confusion Matrix")
    axes[0, 0].set_xlabel("Predicted")
    axes[0, 0].set_ylabel("Actual")
    
    # Precision-Recall Curve
    precision, recall, _ = precision_recall_curve(y_test, y_pred)
    axes[0, 1].plot(recall, precision, marker='.', label=model_name)
    axes[0, 1].set_title("Precision-Recall Curve")
    axes[0, 1].set_xlabel("Recall")
    axes[0, 1].set_ylabel("Precision")
    axes[0, 1].legend()

    # ROC Curve
    fpr, tpr, _ = roc_curve(y_test, y_pred)
    roc_auc = auc(fpr, tpr)
    axes[1, 0].plot(fpr, tpr, color="blue", label=f"AUC = {roc_auc:.2f}")
    axes[1, 0].set_title("ROC Curve")
    axes[1, 0].set_xlabel("False Positive Rate")
    axes[1, 0].set_ylabel("True Positive Rate")
    axes[1, 0].legend()

    # Feature Importance (for RF & DT models)
    if model_name in ["Random Forest", "Decision Tree"]:
        importances = model.feature_importances_
        feature_names = x_train.columns
        sns.barplot(x=importances, y=feature_names, ax=axes[1, 1])
        axes[1, 1].set_title("Feature Importance")
    
    plt.tight_layout()
    plt.show()

def train_model(model_name):
    """Function to train and save the model."""
    try:
        if not os.path.exists(dataset_path):
            messagebox.showerror("Error", "Dataset not found!")
            return None, None, None, None, None

        data = pd.read_csv(dataset_path).dropna()
        if 'fake' not in data.columns:
            messagebox.showerror("Error", "'fake' column missing in dataset!")
            return None, None, None, None, None

        x = data.drop(['fake'], axis=1)
        y = data['fake']
        x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.20, random_state=12)

        model_mapping = {
            "SVM": (SVC(kernel='linear'), "models/svm.joblib"),
            "Random Forest": (RandomForestClassifier(n_estimators=100, random_state=123), "models/random_forest.joblib"),
            "Decision Tree": (DecisionTreeClassifier(random_state=42), "models/decision_tree.joblib"),
        }

        model, model_file = model_mapping[model_name]
        model.fit(x_train, y_train)
        y_pred = model.predict(x_test)

        accuracy = accuracy_score(y_test, y_pred) * 100
        report = classification_report(y_test, y_pred)

        os.makedirs("models", exist_ok=True)
        dump(model, model_file)

        return accuracy, report, model_file, y_test, y_pred, model, x_train

    except Exception as e:
        return None, str(e), None, None, None, None, None

def open_model_window(model_name):
    """Create a separate window for training models with threading."""
    new_window = Toplevel(root)
    new_window.title(model_name)
    new_window.geometry("600x400")

    label = tk.Label(new_window, text=f"{model_name} Training in Progress...", font=("Arial", 16))
    label.pack(pady=20)

    def train_and_display():
        accuracy, report, model_file, y_test, y_pred, model, x_train = train_model(model_name)

        if accuracy is not None:
            result_text = f"Accuracy: {accuracy:.2f}%\n\n{report}"
            model_info = f"Model saved as {model_file}"
        else:
            result_text = f"Error: {report}"
            model_info = ""

        result_label = tk.Label(new_window, text=result_text, bg='khaki', fg='black', font=("Arial", 12), justify="left")
        result_label.pack(pady=20)

        if model_info:
            tk.Label(new_window, text=model_info, font=("Arial", 12)).pack(pady=10)

        # Show plots
        if y_test is not None and y_pred is not None:
            plot_graphs(y_test, y_pred, model, model_name, x_train)

    threading.Thread(target=train_and_display, daemon=True).start()

def open_check_window():
    """Open a new window to check the model."""
    new_window = Toplevel(root)
    new_window.title("Check Model")
    new_window.geometry("400x300")

    label = tk.Label(new_window, text="Checking Model...", font=("Arial", 16))
    label.pack(pady=20)

    try:
        call(['python', 'Check.py'])
    except Exception as e:
        messagebox.showerror("Error", f"Failed to execute Check.py: {e}")

def exit_app():
    root.destroy()
    
def plot_graphs(y_test, y_pred, model, model_name, x_train):
    """Function to generate model evaluation plots."""
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=axes[0, 0])
    axes[0, 0].set_title("Confusion Matrix")
    axes[0, 0].set_xlabel("Predicted")
    axes[0, 0].set_ylabel("Actual")
    
    # Precision-Recall Curve
    precision, recall, _ = precision_recall_curve(y_test, y_pred)
    axes[0, 1].plot(recall, precision, marker='.', label=model_name)
    axes[0, 1].set_title("Precision-Recall Curve")
    axes[0, 1].set_xlabel("Recall")
    axes[0, 1].set_ylabel("Precision")
    axes[0, 1].legend()

    # ROC Curve
    fpr, tpr, _ = roc_curve(y_test, y_pred)
    roc_auc = auc(fpr, tpr)
    axes[1, 0].plot(fpr, tpr, color="blue", label=f"AUC = {roc_auc:.2f}")
    axes[1, 0].set_title("ROC Curve")
    axes[1, 0].set_xlabel("False Positive Rate")
    axes[1, 0].set_ylabel("True Positive Rate")
    axes[1, 0].legend()

    # Feature Importance (for RF & DT models)
    if model_name in ["Random Forest", "Decision Tree"]:
        importances = model.feature_importances_
        feature_names = x_train.columns
        sns.barplot(x=importances, y=feature_names, ax=axes[1, 1])
        axes[1, 1].set_title("Feature Importance")
    elif model_name == "SVM":
        coef = model.coef_.flatten()
        feature_names = x_train.columns
        sns.barplot(x=coef, y=feature_names, ax=axes[1, 1])
        axes[1, 1].set_title("SVM Coefficients")
    
    plt.tight_layout()
    plt.show()

# Buttons to open different models
def open_model_selector():
    open_model_window("SVM")
    open_model_window("Random Forest")
    open_model_window("Decision Tree")


# Adjust button positions to align with the layout in the provided image

# Button for "Train Model"
combined_button = tk.Button(root, text="Train Model", command=open_model_selector,
                            width=20, height=2, bg="#001f3f", fg="cyan", font=("Arial", 14, "bold"), relief="raised", bd=3)
combined_button.place(x=200, y=300)  # Position adjusted to align with the first box

# Button for "Check"
button4 = tk.Button(root, text="Check", command=open_check_window,
                    width=20, height=2, bg="#001f3f", fg="cyan", font=("Arial", 14, "bold"), relief="raised", bd=3)
button4.place(x=200, y=400)  # Position adjusted to align with the second box

# Button for "Exit"
exit_button = tk.Button(root, text="Exit", command=exit_app,
                        width=20, height=2, bg="#001f3f", fg="cyan", font=("Arial", 14, "bold"), relief="raised", bd=3)
exit_button.place(x=200, y=500)  # Position adjusted to align with the third box



root.mainloop()