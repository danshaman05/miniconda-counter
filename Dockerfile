# Use the official Anaconda3 base image
FROM continuumio/miniconda3

LABEL authors="grohol"

# Set the working directory inside the container
WORKDIR /app

# Copy your Python script from your computer into the container
COPY counter.py .

# DG: This is from Pycharm template:
#ENTRYPOINT ["top", "-b"]

# Run the script when the container starts
CMD ["python", "counter.py"]