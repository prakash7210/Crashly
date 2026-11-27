// @ts-ignore React types may be unavailable in the current environment.
import { createElement, StrictMode } from "react";
// @ts-ignore React DOM types may be unavailable in the current environment.
import { createRoot } from "react-dom/client";
import App from "./App";
// @ts-ignore CSS is loaded by the bundler.
import "./styles.css";
createRoot(document.getElementById("root")!).render(
  createElement(StrictMode, null, createElement(App)),
);
