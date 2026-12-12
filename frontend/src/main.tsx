import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Route, Routes } from "react-router-dom";
import Layout from "./components/Layout";
import AnalysisPage from "./pages/AnalysisPage";
import HomePage from "./pages/HomePage";
import ReviewPage from "./pages/ReviewPage";
import TasksPage from "./pages/TasksPage";
import "./styles.css";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<HomePage />} />
          <Route path="/analiz/:analysisId" element={<AnalysisPage />} />
          <Route path="/analiz/:analysisId/inceleme" element={<ReviewPage />} />
          <Route path="/gorevler" element={<TasksPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  </StrictMode>,
);
