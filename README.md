# Social Media Content Analyzer

Upload a PDF or image of a social-media post to extract its text and receive engagement-focused feedback. The app supports drag-and-drop and file-picker uploads, parses PDFs with PyMuPDF, and uses Tesseract OCR for images.

React + Vite powers the frontend; FastAPI validates uploads, processes files ephemerally, and returns structured analysis. The app uses deterministic local analysis by default, so it remains usable without credentials. To opt into Gemini-powered suggestions, set both `GEMINI_API_KEY=your_key` and `USE_GEMINI_ANALYSIS=true` in `backend/.env`.

## Run locally

1. In `backend`, create and activate a virtual environment, then run `pip install -r requirements.txt`.
2. Optional: create `backend/.env` with `GEMINI_API_KEY=your_key` and `USE_GEMINI_ANALYSIS=true`.
3. Start the API with `uvicorn app:app --reload`.
4. In `frontend`, run `npm install` then `npm run dev`.

Supported formats are PDF, PNG, JPG, JPEG, and WEBP, up to 10 MB. For image OCR, install Tesseract and add it to PATH; the conventional Windows installation path is detected automatically.

## Deploy

Deploy the FastAPI API to Render using `render.yaml` at the repository root. Deploy `frontend` to Vercel and configure its `VITE_API_URL` environment variable with the deployed Render API URL. A matching example is in `frontend/.env.example`.

## Approach (under 200 words)

The application uses a React and Vite frontend with a FastAPI backend. Users can drag and drop, or browse for, PDF and image files. The backend validates each upload by extension and size before processing it. Native PDF text is extracted with PyMuPDF, while image text is read using Tesseract OCR. Uploaded files are stored only temporarily and removed after processing.

The extracted text is transformed into a structured social-media analysis containing an engagement score, tone, audience, strengths, opportunities, improvement suggestions, a rewritten caption, and hashtags. A deterministic local analysis keeps the core experience available without external credentials; Gemini analysis can be enabled optionally through environment variables. The frontend presents the results in an accessible, responsive layout with loading and error states. The deployment setup separates the API (Render) from the static frontend (Vercel), using an environment variable for the API URL.