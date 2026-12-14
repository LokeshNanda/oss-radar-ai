---
title: Misakago/langcore-live2d-studio
source: https://github.com/Misakago/langcore-live2d-studio
stars: 3303
category: Web & Frontend
---

# Misakago/langcore-live2d-studio

- **URL**: https://github.com/Misakago/langcore-live2d-studio
- **Stars**: 3303
- **Language**: TypeScript
- **Category**: Web & Frontend
- **Topics**: 2d-animation, agent-skills, ai-agent, anime, arkit, avatar, cloudflare-workers, face-tracking, gemini, live2d, mediapipe, nano-banana-3, physics, react, typescript, vtuber, webgl2, zero-sdk

## What it does
LangCore Live2D Studio is an open-source web application that allows users to create and interact with 2D animated characters using WebGL2 technology. It supports features like face tracking, lip-syncing, and character customization, enabling users to generate holographic cards from their favorite moments.

## Why it's interesting
This project stands out due to its use of a self-developed WebGL2 engine that does not rely on proprietary SDKs, allowing for greater flexibility and privacy. Additionally, it integrates advanced features like real-time physics simulation and local face tracking using MediaPipe, which enhances the user experience without compromising data privacy.

## How it works
The application is built primarily in TypeScript and utilizes a custom WebGL2 engine for rendering 2D animations. It employs MediaPipe for face tracking and includes a physics engine for realistic character movements. Users can run the application locally or deploy it to Cloudflare Workers for online access. The README provides detailed instructions for setting up the environment, including commands for installation and deployment, but does not specify the overall architecture or dependencies beyond those mentioned.

## Get started in 5 minutes
1. Clone the repository: `git clone https://github.com/Misakago/langcore-live2d-studio`
2. Navigate into the directory: `cd langcore-live2d-studio`
3. Install dependencies: `npm install`
4. Start the development server: `npm run dev`
5. Open your browser to `http://localhost:3000` to access the studio.

## Watch out for
The project is licensed under AGPL-3.0, which may impose restrictions on commercial use. Additionally, while the application supports local face tracking, it requires camera and microphone access, which may raise privacy concerns for some users. The README does not provide extensive documentation on potential limitations or known issues, so users should be prepared for possible gaps in support.
