# Setting Up and Running Ollama on Windows (PowerShell)

This guide explains how to install Ollama on Windows, verify that it works properly in PowerShell, download and run local language models, and save outputs into text files for coursework and testing.

## Why Use Ollama Locally?

Running models locally with Ollama lets you test prompts and scripts on your own machine without sending every request to an external cloud API during development. Once a model is downloaded, you can experiment quickly and keep clean local logs for your assignments.

## Prerequisites

Before installing Ollama, make sure your system has:

- **Operating System:** Windows 10 or Windows 11 (64-bit)
- **Memory (RAM):** At least 8 GB RAM (16 GB or more is recommended for smoother responses)
- **Storage Space:** Enough free disk space for the Ollama installer and downloaded model files
- **Network Access:** Required during installation and when pulling a model for the first time

## Step 1: Install Ollama Using PowerShell

Open a PowerShell window and run the official installation command:

```powershell
irm [https://ollama.com/install.ps1](https://ollama.com/install.ps1) | iex