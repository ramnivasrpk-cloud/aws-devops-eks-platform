
import { useState } from "react";
import axios from "axios";
import "./style.css";

const API = import.meta.env.VITE_API_URL || "http://localhost:8000";

function App() {
  const [file, setFile] = useState(null);
  const [prompt, setPrompt] = useState(
    "Make this photograph move naturally with subtle cinematic motion"
  );
  const [status, setStatus] = useState("");
  const [result, setResult] = useState(null);

  async function animatePhoto() {
    if (!file) {
      alert("Please select a photograph");
      return;
    }

    try {
      setStatus("Uploading photograph...");

      const upload = await axios.post(`${API}/upload-url`, {
        filename: file.name,
        content_type: file.type
      });

      await axios.put(upload.data.upload_url, file, {
        headers: { "Content-Type": file.type }
      });

      const imageUrl = upload.data.upload_url.split("?")[0];

      setStatus("AI is generating your animation...");

      const response = await axios.post(`${API}/animate`, {
        image_url: imageUrl,
        prompt
      });

      setResult(response.data);
      setStatus("Animation request submitted!");
    } catch (error) {
      console.error(error);
      setStatus("Something went wrong. Check backend logs.");
    }
  }

  return (
    <main className="container">
      <h1>PhotoMotion AI</h1>
      <p>Turn your photographs into animated videos.</p>

      <input
        type="file"
        accept="image/jpeg,image/png,image/webp"
        onChange={(e) => {
          setFile(e.target.files[0]);
          setResult(null);
        }}
      />

      {file && (
        <img
          src={URL.createObjectURL(file)}
          alt="Selected photograph"
          width="250"
        />
      )}

      <textarea
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
      />

      <button onClick={animatePhoto}>
        Animate My Photo
      </button>

      <p>{status}</p>

      {result && (
        <pre>{JSON.stringify(result, null, 2)}</pre>
      )}
    </main>
  );
}

export default App;

