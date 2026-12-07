# Student Guide: Installing and Running Ollama on Windows (PowerShell)

This guide covers setting up Ollama on a Windows PC, pulling a local Large Language Model (LLM), and interacting with it through Windows PowerShell.

## Prerequisites

Make sure your Windows system meets these baseline requirements before starting:

- **Operating System:** Windows 10 or Windows 11
- **RAM:** Minimum 8 GB RAM (16 GB+ recommended for smoother runs)
- **Free Disk Space:** At least 10 GB of free storage
- **Internet Connection:** Needed initially to download Ollama and model weights (models can run offline once downloaded)

## Step 1: Install Ollama on Windows

1. Open your browser and visit the official Ollama site: `https://ollama.com/download`
2. Select **Download for Windows** to get `OllamaSetup.exe`.
3. Double-click `OllamaSetup.exe` and click **Install**.
4. Let the setup finish. Ollama runs automatically in the background and shows a llama icon in the Windows system tray.

## Step 2: Open Windows PowerShell and Verify Installation

1. Press the **Windows Key**, type `PowerShell`, and open **Windows PowerShell**.
2. Confirm the Ollama CLI is installed by running:
   ```powershell
   ollama --version