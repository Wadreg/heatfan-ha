# Heatfan WiFi Controller voor Home Assistant (NL / EN)


[![hacs_badge](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://github.com/hacs/integration)

*(English version below)*

---

## 🇳🇱 Nederlands

Een onofficiële Home Assistant-integratie om **Heatfan WiFi Controllers** uit te lezen en te bedienen via je eigen Heatfan-appaccount.

### Functies
- **Automatische herkenning** van alle kamers en Heatfan WiFi Controllers die aan je account zijn gekoppeld.
- **Sensoren per controller:**
  - Radiatortemperatuur (`°C`)
  - Huidige ventilatorsnelheid (`0–10`)
  - Temperatuurtrend (`rising`, `falling`, `stable`)
  - Wifi-signaalsterkte (`dBm`)
  - Printplaattemperatuur (`°C`)
- **Bediening per controller:**
  - Keuzemenu voor de bedrijfsmodus (`Uit (0)` en `Modus 1` t/m `Modus 6 (Boost)`).

### Installatie via HACS / Marktplaats
1. Open **Marktplaats** (of **HACS** voor oudere versies) in Home Assistant.
2. Klik rechtsboven op de **drie puntjes (⋮)** en kies **Aangepaste repositories** (*Custom repositories*).
3. Plak de URL `https://github.com/Wadreg/heatfan-ha` en kies als categorie **Integratie** (*Integration*).
4. Klik op **Installeren / Downloaden** en herstart Home Assistant.
5. Ga naar **Instellingen** > **Apparaten & diensten** > **Integratie toevoegen**, zoek naar **Heatfan WiFi Controller** en log in met het e-mailadres en wachtwoord van je Heatfan-app.

### Disclaimer
Dit is een onafhankelijke, door de community ontwikkelde integratie en is **niet** gelieerd aan, goedgekeurd door of ondersteund door Heatfan. *Heatfan* is een geregistreerd handelsmerk van de betreffende eigenaar. Het gebruik van deze integratie is volledig op eigen risico.

---

## 🇬🇧 English

An unofficial Home Assistant custom integration to monitor and control **Heatfan WiFi Controllers** using your Heatfan app account.

### Features
- **Automatic discovery** of all rooms and Heatfan WiFi Controllers linked to your account.
- **Sensors per controller:**
  - Radiator Temperature (`°C`)
  - Current Fan Speed (`0–10`)
  - Temperature Trend (`rising`, `falling`, `stable`)
  - Wi-Fi Signal Strength (`dBm`)
  - Board Temperature (`°C`)
- **Control per controller:**
  - Operating Mode selector (`Off (0)` and `Mode 1` through `Mode 6 (Boost)`).

### Installation via HACS / Marketplace
1. Open **Marketplace** (or **HACS** in older versions) in Home Assistant.
2. Click the three dots in the top right corner and select **Custom repositories**.
3. Add the URL `https://github.com/Wadreg/heatfan-ha` and select category **Integration**.
4. Click **Install / Download** and restart Home Assistant.
5. Go to **Settings** > **Devices & Services** > **Add Integration**, search for **Heatfan WiFi Controller**, and log in with your Heatfan app email and password.

### Disclaimer
This is an independent, community-developed integration and is **not** affiliated with, endorsed by, or supported by Heatfan. *Heatfan* is a trademark of its respective owner. Use this integration at your own risk.
