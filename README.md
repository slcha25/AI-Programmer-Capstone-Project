# AWS AI Programmer: Learning Journey and Projects

This repository holds the two projects I built in the Udacity **Future AWS AI Programmer** program (nd915):

1. **Pet Image Classifier**: uses pre-trained image models to tell dogs from other things and to name the dog breed.
2. **SentimentScope**: a transformer model I trained from scratch to decide whether a movie review is positive or negative.

The program took me from basic Python to building and training a transformer neural network with PyTorch.

---

## Table of Contents

- [Program Objective](#program-objective)
- [What I Learned, in Order](#what-i-learned-in-order)
- [Technical Skills Gained](#technical-skills-gained)
- [Project 1: Pet Image Classifier](#project-1-pet-image-classifier)
- [Project 2: SentimentScope (Movie Review Sentiment)](#project-2-sentimentscope-movie-review-sentiment)
- [Repository Structure](#repository-structure)
- [How to Run](#how-to-run)

---

## Program Objective

The goal of the program is to give a strong foundation for AI programming:

- Write clean, organized Python code for AI tasks.
- Work with data using NumPy, pandas and Matplotlib.
- Understand how neural networks learn (perceptrons, gradient descent, backpropagation).
- Build, train, test and save neural networks with PyTorch.
- Understand transformers, the model type behind tools like ChatGPT, and build one for a real task.

---

## What I Learned, in Order

### Part 1: Introduction to Python for AI Programmers

| Step | Topic | What it covers |
| --- | --- | --- |
| 1 | Data types and operators | Numbers, strings, booleans, type conversion, string methods like `split()` |
| 2 | Data structures | Lists, tuples, sets, dictionaries, and nested (compound) structures |
| 3 | Control flow | `if` statements, `for` and `while` loops, `break` / `continue`, `zip`, `enumerate`, list comprehensions |
| 4 | Functions | Defining functions, variable scope, docstrings, lambda expressions |
| 5 | Scripting | Running scripts, user input, handling errors with `try` / `except`, reading and writing files, importing modules and third-party libraries |
| 6 | Object-oriented programming | Classes, objects, methods, magic methods, inheritance, modules, packages, virtual environments, publishing to PyPI |
| 7 | **Project 1** | Pet Image Classifier |

### Part 2: NumPy, pandas and Matplotlib

| Step | Topic | What it covers |
| --- | --- | --- |
| 1 | Anaconda | Managing packages and environments |
| 2 | Jupyter Notebooks | Code cells, Markdown cells, magic keywords, converting notebooks |
| 3 | NumPy | Creating arrays, slicing, boolean indexing, sorting, math and broadcasting |
| 4 | pandas | Series and DataFrames, selecting data, handling missing values (NaN), loading data from files |
| 5 | Matplotlib and Seaborn | Bar charts, pie charts, histograms, scatter plots, heat maps, box and violin plots, faceting, line plots |

### Part 3: Neural Networks and Deep Learning

| Step | Topic | What it covers |
| --- | --- | --- |
| 1 | Intro to neural networks | Classification, linear boundaries, perceptrons, error functions, softmax, one-hot encoding, cross-entropy, logistic regression |
| 2 | Gradient descent | The math and code of gradient descent, multilayer perceptrons, feedforward, backpropagation (built with NumPy) |
| 3 | Training neural networks | Overfitting vs underfitting, early stopping, regularization, dropout, activation functions, batch vs stochastic gradient descent, learning rate decay, momentum |
| 4 | Deep learning with PyTorch | Tensors, building networks with `nn.Module`, training loops, validation, saving and loading models, loading image data, GPU training, transfer learning |

### Part 4: Transformers with PyTorch

| Step | Topic | What it covers |
| --- | --- | --- |
| 1 | Intro to transformers | How ChatGPT and GPT work, natural language processing basics, word embeddings, why RNNs have limits |
| 2 | Building a transformer | Tokenizers, Datasets and DataLoaders, embeddings and positional encoding, self-attention, masking, transformer blocks, training and validation loss |
| 3 | Pre-trained transformers | Model limits and scaling, other architectures, the Hugging Face library, text generation with temperature and top-k sampling |
| 4 | **Project 2** | SentimentScope |

---

## Technical Skills Gained

| Area | Skills |
| --- | --- |
| Python | Functions, dictionaries, loops, list comprehensions, error handling, file I/O, OOP, modules and packages |
| Command line | `argparse` command-line arguments, running scripts and batch shell scripts |
| Data handling | NumPy arrays, pandas DataFrames, data cleaning, train / validation / test splits |
| Data visualization | Matplotlib and Seaborn charts with clear titles and labels |
| Machine learning basics | Classification, loss functions, gradient descent, backpropagation, overfitting control |
| Deep learning | PyTorch tensors, `nn.Module`, `Dataset` and `DataLoader`, training loops, the AdamW optimizer, GPU use, checkpoints |
| Computer vision | Using pre-trained CNNs (ResNet, AlexNet, VGG) trained on ImageNet |
| NLP and transformers | Subword tokenization with Hugging Face, embeddings, multi-head self-attention, transformer blocks, mean pooling for classification |
| Model evaluation | Accuracy, comparing models, reading results to choose the best model |
| Tools | VS Code, Jupyter Notebook, Anaconda, Git and GitHub |

---

## Project 1: Pet Image Classifier

### The problem

A city dog show lets people register their dogs with a photo. Some people try to register pets that are not dogs. The job is to use existing image classifiers to check:

1. Is the image a dog or not a dog?
2. If it is a dog, what breed is it?
3. Which of the three models (ResNet, AlexNet, VGG) does the best job, and how long does each take?

The models were already trained. The focus of this project is the **Python code around them**.

### The logic, in simple steps

1. **Read the settings.** The user picks the image folder, the model and the dog names file from the command line.
2. **Make the true labels.** Each file name holds the real answer. For example, `Golden_retriever_05182.jpg` becomes the label `golden retriever`.
3. **Ask the model.** Each image goes through the chosen CNN, which returns its best guess (for example `golden retriever` or `kuvasz`).
4. **Compare.** If the true label is found in the model's answer, it counts as a match.
5. **Dog or not dog.** Both the true label and the model's guess are checked against a list of dog names (`dognames.txt`).
6. **Count the results.** Work out the percentage of correct dogs, correct not-dogs and correct breeds.
7. **Print a report**, including the mistakes, plus the total run time.

### Pipeline diagram

```mermaid
flowchart TD
    A["Command line input<br/>--dir  --arch  --dogfile"] --> B["get_input_args.py<br/>Read user settings"]
    B --> C["get_pet_labels.py<br/>Turn file names into true labels"]
    C --> D["classify_images.py<br/>Run the pre-trained CNN<br/>ResNet / AlexNet / VGG"]
    D --> E["adjust_results4_isadog.py<br/>Check dog or not dog<br/>using dognames.txt"]
    E --> F["calculates_results_stats.py<br/>Count matches and percentages"]
    F --> G["print_results.py<br/>Print summary and mistakes"]
    G --> H["check_images.py<br/>Show total run time"]

    R[("results dictionary<br/>shared by every step")] -.-> C
    R -.-> D
    R -.-> E
    R -.-> F
```

All steps share one **results dictionary**. Each step adds more information about each image, so the dictionary grows as it moves through the pipeline.

### Results (40 test images: 30 dogs, 10 not dogs)

| Model | Correct dogs | Correct not-dogs | Correct breed | Label match |
| --- | --- | --- | --- | --- |
| ResNet | 100.0% | 90.0% | 90.0% | 82.5% |
| AlexNet | 100.0% | 100.0% | 80.0% | 75.0% |
| **VGG** | **100.0%** | **100.0%** | **93.3%** | **87.5%** |

**Best model: VGG.** It had the highest breed accuracy and made no dog / not-dog mistakes. AlexNet was the fastest but least accurate, which shows the trade-off between speed and accuracy.

I also tested my own 4 images (a dog, the same dog flipped, a sea turtle and a table). All three models got dog vs not-dog right. VGG and ResNet gave the same breed for the original and the flipped dog, but AlexNet changed its answer from corgi to chihuahua, which shows it is less stable.

### Solution and Impact

**What I solved**

The dog show had no way to check registrations, so anyone could sign up a cat, a rabbit or even a photo of a table. I built an automatic check that looks at each photo and answers two questions: is this a dog, and what breed is it? I also tested three AI models side by side so the organizers would know which one to trust.

**The solution I figured out**

- **A full checking pipeline.** I wrote six small programs that connect into one tool: read the photos, get the true label from each file name, ask the AI model, compare the answers, decide dog or not-dog, and print a clear report.
- **A fair way to judge the models.** The models give long answers like "pembroke, pembroke welsh corgi, corgi". I wrote matching logic that checks whether the real label is inside that answer, and a second check against a master list of dog names. This means a model gets credit for naming the right animal even when its wording is different.
- **A clear model choice backed by data.** I ran all three models on the same 40 images and timed each run, then also tested them on photos of my own. The data pointed to **VGG** as the best choice.
- **A robustness test.** I flipped one dog photo to see whether the models gave the same answer. This showed that AlexNet changes its answer on the same dog, which a simple accuracy score would not have shown.

**The impact**

- **Every fake entry caught.** With VGG, 100% of the non-dog photos were flagged and 100% of the real dogs were accepted. No real dog would be turned away and no fake pet would get in.
- **Breed check accurate 93.3% of the time**, so organizers only need to look by hand at a small number of breed labels instead of checking every entry.
- **A clear recommendation.** The organizers get a model choice they can explain: VGG is the most accurate and the most stable. AlexNet is faster, but it made more mistakes.
- **Manual review becomes automatic.** Checking every registration photo by hand would take a volunteer hours. The tool checks a full folder of photos in seconds.
- **Reusable tool.** It runs from one command, so anyone can check a new folder of photos or try another model without changing the code.

### Skills I applied

- Command-line arguments with `argparse`
- String cleaning (`lower()`, `split()`, `isalpha()`, `strip()`) to build labels from file names
- Dictionaries and lists to store and update results
- Loops and conditions to compare labels
- Reading text files (`dognames.txt`)
- Splitting the program into small functions, one file per task
- Timing code with the `time` module
- Batch testing all three models with shell scripts
- Debugging in VS Code

---

## Project 2: SentimentScope (Movie Review Sentiment)

### The problem

SentimentScope is a project for a streaming platform that wants to understand how viewers feel about movies. The task is to build a model that reads an IMDB movie review and says whether it is **positive (1)** or **negative (0)**.

The project goal was **more than 75% accuracy** on the test set. My model reached **77.61%**.

### The logic, in simple steps

1. **Load the data.** 50,000 IMDB reviews (25,000 for training, 25,000 for testing), split evenly between positive and negative.
2. **Explore the data.** Check the counts, missing values, duplicates and review lengths with charts. About 88% of reviews are longer than the 128 tokens the model reads, so long reviews get cut short.
3. **Split the data.** Shuffle, then keep 90% for training (22,500) and 10% for validation (2,500).
4. **Turn words into numbers.** The `bert-base-uncased` tokenizer splits text into subword tokens, then pads or cuts each review to 128 tokens. HTML tags like `<br />` are removed.
5. **Build the model.** A small GPT-style transformer, changed for classification:
   - Token embedding plus position embedding
   - 4 transformer blocks, each with 4 attention heads and a feed-forward layer
   - **Mean pooling:** average all token outputs into one vector per review
   - A final linear layer that gives 2 scores (negative, positive)
6. **Train the model.** 5 epochs with cross-entropy loss and the AdamW optimizer on a GPU. After each epoch, check validation loss and accuracy, and save the best model.
7. **Test the model.** Load the best saved model and measure accuracy on the 25,000 unseen test reviews.
8. **Use the model.** A simple `SentimentPredictor` class loads the saved model and predicts the feeling of new reviews.

### Pipeline diagram

```mermaid
flowchart TD
    A["IMDB dataset<br/>50,000 reviews"] --> B["load_dataset()<br/>Read text files into pandas"]
    B --> C["Explore<br/>Stats, label chart, length chart"]
    C --> D["Shuffle and split<br/>Train 22,500 / Validation 2,500 / Test 25,000"]
    D --> E["IMDBDataset + DataLoader<br/>Clean text, BERT tokenizer,<br/>128 tokens, batch size 32"]
    E --> F

    subgraph F["DemoGPT model (built from scratch)"]
        direction TB
        F1["Token embedding + position embedding"] --> F2["4 x Transformer block<br/>multi-head attention + feed-forward"]
        F2 --> F3["Layer norm"]
        F3 --> F4["Mean pooling<br/>one vector per review"]
        F4 --> F5["Linear classifier<br/>2 outputs"]
    end

    F --> G["Training loop<br/>CrossEntropyLoss + AdamW, 5 epochs"]
    G --> H["Validation each epoch<br/>Save best checkpoint"]
    H --> I["Test on 25,000 reviews<br/>Accuracy 77.61%"]
    I --> J["SentimentPredictor<br/>Positive or negative for new reviews"]
```

### Results

| Stage | Validation accuracy |
| --- | --- |
| Before training (random) | 50.32% |
| Epoch 1 | 73.20% |
| Epoch 2 | 77.52% |
| Epoch 3 | 79.08% |
| Best (epoch 5) | 80.32% |

**Final test accuracy: 77.61%**, above the 75% target.

Example predictions:

| Review | Prediction |
| --- | --- |
| "The movie was a rollercoaster of emotions, and I loved every moment of it!" | positive |
| "The plot was predictable, and the acting was subpar. A waste of time." | negative |

### Solution and Impact

**What I solved**

A streaming platform gets thousands of written reviews, far too many for people to read one by one. Without a tool, the company cannot quickly tell which movies viewers love and which ones they dislike. I built a model that reads a review and labels it positive or negative automatically.

**The solution I figured out**

- **Turned a text generator into a classifier.** The starting model was built to write text, one word at a time. I changed it to give a single answer per review. It averages what the model learned about every word (mean pooling) and passes that through a final layer that gives two scores, positive and negative.
- **Built a clean data pipeline.** I wrote a custom PyTorch `Dataset` that removes HTML noise, turns text into tokens and makes every review the same length. It prepares each review only when it is needed, so memory stays low even with 50,000 reviews.
- **Prevented a hidden data problem.** The original data had all positive reviews first. I shuffled it before splitting, so the validation set has a fair mix (1,247 positive and 1,253 negative) and the accuracy number can be trusted.
- **Trained smart, not just longer.** I tracked validation loss and accuracy after every epoch and saved only the best version of the model. This keeps the best result and avoids an overfitted version that only memorized the training data.
- **Made it ready to use.** I wrote a `SentimentPredictor` class that loads the saved model and labels new reviews in one call, with a confidence score for each.

**The impact**

- **Beat the project target.** The model reached **77.61% accuracy on 25,000 reviews it had never seen**, above the 75% goal. That is about 27.6 points better than random guessing (50.32% before training).
- **Built from scratch, not borrowed.** I trained the model's own weights from zero instead of using a ready-made model like BERT. The only pre-built part was the tokenizer that splits text into tokens. This shows I understand how a transformer works on the inside.
- **Large-scale review reading.** The model can label a full set of 25,000 reviews in minutes, where a person would need weeks. This gives the business a quick view of how viewers feel about each movie.
- **Ready for real use.** Because the model is saved and wrapped in a simple prediction class, it can be plugged into a dashboard or app to label new reviews as they come in.
- **A clear path to improve.** My data exploration showed that 88% of reviews are longer than the 128 tokens the model reads. This explains where accuracy is lost and shows the next step: let the model read longer reviews.

### Skills I applied

- Loading many text files with a helper function and `os.path`
- Data exploration with pandas and Matplotlib
- Shuffling and splitting data to avoid a biased validation set
- Subword tokenization with Hugging Face `AutoTokenizer`
- Writing a custom PyTorch `Dataset` (`__init__`, `__len__`, `__getitem__`) and using `DataLoader`
- Changing a text-generation transformer into a classifier (mean pooling plus a classifier layer)
- Writing the training loop: forward pass, loss, `zero_grad()`, `backward()`, `optimizer.step()`
- Tracking train and validation loss to watch for overfitting
- Saving and loading model checkpoints
- Writing an accuracy function and a reusable prediction class
- Checking work with `assert` statements and shape tests

---

## Repository Structure

```
project/
├── Pet Classifier/
│   ├── check_images.py              # Main program that runs the full pipeline
│   ├── get_input_args.py            # Reads command-line arguments
│   ├── get_pet_labels.py            # Builds true labels from file names
│   ├── classify_images.py           # Runs the CNN and compares labels
│   ├── adjust_results4_isadog.py    # Marks dog or not dog
│   ├── calculates_results_stats.py  # Works out counts and percentages
│   ├── print_results.py             # Prints the final report
│   ├── classifier.py                # Pre-trained CNN wrapper (provided)
│   ├── dognames.txt                 # List of valid dog names
│   ├── pet_images/                  # 40 test images
│   ├── uploaded_images/             # My own 4 test images
│   ├── run_models_batch.sh          # Runs all 3 models on pet_images
│   ├── run_models_batch_uploaded.sh # Runs all 3 models on uploaded_images
│   └── *_pet-images.txt             # Saved results for each model
└── Movie Review_Capstone Project/
    └── SentimentScope.ipynb         # Full sentiment analysis notebook
```

---

## How to Run

### Pet Image Classifier

```bash
cd "Pet Classifier"
pip install torch torchvision pillow

# Run one model
python check_images.py --dir pet_images/ --arch vgg --dogfile dognames.txt

# Run all three models and save the results
sh run_models_batch.sh
```

### SentimentScope

1. Open `Movie Review_Capstone Project/SentimentScope.ipynb` in Jupyter.
2. Install the packages: `pip install torch transformers pandas matplotlib`
3. Run the cells from top to bottom. A GPU is strongly recommended for training.

---

## Acknowledgements

Both projects were completed as part of the Udacity Future AWS AI Programmer program. The starter code, `classifier.py`, and the base transformer classes were provided by the course. The IMDB dataset is from Stanford AI Lab (Maas et al., 2011).
