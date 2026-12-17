# Sign Language Translator · First version

A team project for recognizing individual ASL alphabet signs from webcam images. This version uses a MobileNetV2 classifier with a Flask and Socket.IO backend. The [next version](https://github.com/anuushka-dev/Sign-Language-Translator) explores a PyTorch model that also uses hand landmarks.

## Run in GitHub Codespaces

[Open ASL practice in Codespaces](https://codespaces.new/anuushka-dev/Sign-Language-translator-v1). Choose `main`, click **Create codespace**, then open **Terminal → New Terminal** and run this from the repository root.

```sh
bash .devcontainer/run.sh
```

When the server is ready, open **Ports → 5173 → Open in Browser**. Choose letters to build a sentence and try **Space**, **Delete** and **Clear**. Practice mode keeps the camera, Socket.IO connection and speech off. See [local setup](#local-setup) for recognition with a trained checkpoint.

Press **Ctrl+C** to stop the server. Save your changes and [stop the codespace](https://github.com/codespaces) to end compute usage.

## My contribution

I worked on the model and backend. I trained the classifier, used MediaPipe to locate and crop hands, connected the prediction service to the React interface and integrated speech output and Hindi translation. The team built the frontend.

## Repository guide

| Component | Role |
| --- | --- |
| [Training](ml_model/model.py) | Fine-tunes an image classifier with TensorFlow and Keras. |
| [API](backend/app.py) | Processes frames, returns predictions through Socket.IO and handles speech requests. |
| [Web client](frontend/src/App.js) | Displays the webcam and recognition results. |

## Local setup

The dataset and trained model are external to this repository. The backend expects a compatible checkpoint at `ml_model/trained_model/asl_model_mobilenet.h5`. The training script writes `asl_image_model.h5` relative to its working directory. If retraining, update the dataset path, create the output directory and check that the model’s classes match the backend before pointing it to the new file.

From the repository root, activate a Python virtual environment and start the backend.

```sh
cd backend
python -m pip install -r requirements.txt
python app.py
```

In another terminal at the repository root, run the client.

```sh
cd frontend
npm ci
npm start
```

Use the development server on a trusted local machine. The recognizer handles individual signs. Continuous ASL translation requires additional modeling of movement and context.

## License

MIT License.
