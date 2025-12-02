# Udacity Project: Pre-built Image Classifier

This repository is a fork of the Udacity AIPND-revision project and contains a small image-classification utility that uses pre-trained CNN architectures (ResNet / AlexNet / VGG) to classify pet images.

**Fork Source:** https://github.com/udacity/AIPND-revision

## Python Requirements
- Python version: 3.6 (this project targets Python 3.6)
- Install runtime dependencies with:

```powershell
python -m pip install -r requirements.txt
```

## Quick Usage
- From the project root run (example, PowerShell):

```powershell
cd intropyproject-classify-pet-images
python .\check_images.py --dir .\pet_images --arch vgg --dogfile dognames.txt
```

To test the uploaded images (the repository `uploaded_images` folder contains 5 images):

```powershell
python .\check_images.py --dir .\uploaded_images --arch resnet --dogfile dognames.txt
```

## Additional notes
While implementing the soltuion, I have changed a few things to make it more fun for myself by challenging myself to add a few things. I'm detailing them here.

### Debug flag
A debug flag has been added during development to enable more verbose output. To leverage this, simply run `check_images.py --debug=true`. Search for `debug` in the codebase (for example in `check_images.py`) to enable or disable extra logging.

### Emojis in the print_results file
I wanted to spruce up the results a bit with emojis. However, I ran into issues running this on Windows. As a result, I have ensured that the console is set to `UTF-8` through the following code in `check_images.py`.

```python
import sys, io
try:
    sys.stdout.reconfigure(encoding='utf-8')
except AttributeError:
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
```

### Curiosity: AI-generated content
I have added an AI-generated golden retriever in `uploaded_images/`. I wanted to check if the classifier would work well with AI generated content, which it did.

### Removal of hints and GitHub Actions
To remove clutter of the repository, I have removed the hints files. Also, I have removed the GitHub Actions.