\## GAM537 — The Forgotten Valley



\*\*Student:\*\* Seyed Amirali Jahanbakhsh Mashhadi  

\*\*Semester:\*\* Fall 2026  

\*\*Engine:\*\* Unreal Engine 5.8  

\*\*Platform:\*\* Windows 64-bit



\### Repository contents



\- Lab 08 — Audio and Soundscapes

\- Lab 09 — Relic Visuals and Save System

\- Lab 10 — NPC AI Guard

\- Final Project — The Forgotten Valley

\- Final Game Design Document

\- Presentation, screenshots and gameplay recordings

\- Unreal Engine source project

\- Packaged Windows game



\### Download instructions



This repository uses Git Large File Storage (Git LFS) because of the size of the Unreal Engine assets.



Please install Git and Git LFS before downloading. Downloading the repository using the ordinary GitHub ZIP option may result in missing game assets.



Open Windows Command Prompt and run:



```cmd

git lfs install

git clone -c core.longpaths=true https://github.com/Amiralijhn/The\_Forgotten\_valley.git "C:\\GAM537Review"

cd /d "C:\\GAM537Review"

git lfs pull

```



Allow approximately 100 GB of available disk space for the full repository and its local Git storage.



\### Reconstructing the packaged game



Due to GitHub's individual file-size restrictions, one packaged game container was divided into three parts. These parts were verified against the original using SHA-256 checksums.



Run the following command from the downloaded repository's root directory:



```cmd

powershell -NoProfile -ExecutionPolicy Bypass -File ".\\Rebuild\_Playable\_Game.ps1"

```



The script reconstructs the original game container and verifies its checksum.



\### Launching the game



Navigate to:



```text

Final project/

&#x20;   The\_Forgotten\_Valley\_Playable\_Game/

&#x20;       Windows/

&#x20;           GAM537\_ThirdPerson.exe

```



Double-click GAM537\_ThirdPerson.exe.



\### Download verification



On December 20, 2026, I downloaded the packaged game directly from GitHub, successfully retrieved all 46 required LFS objects, reconstructed the game container, and tested the downloaded game.



The gameplay tests passed, including movement, quests, treasure collection, NPC interaction, menus and game exit.



\### AI disclosure — GitHub submission



ChatGPT 6.2 was used to assist with troubleshooting GitHub file-size restrictions, Git LFS configuration, PowerShell commands, file splitting, checksum verification and repository preparation. I executed the commands and performed the verification tests on my computer.

