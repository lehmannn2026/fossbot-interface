# FOSSBot Interface

Projekt interfejsu do sterowania robotem FOSSBot
z wykorzystaniem ROS 2 Jazzy, Python i OpenCV.

## Funkcjonalności

- Sterowanie robotem za pomocą myszy.
- Podgląd obrazu z kamery.
- Wyświetlanie prędkości i pozycji robota.
- Uruchamianie węzłów za pomocą pliku launch.
- Obsługa dwóch kontenerów Docker Compose.

## Instalacja

Wymagany jest Docker oraz Docker Compose.

    git clone https://github.com/LRMPUT/FOSSBotEduSim.git
    cd FOSSBotEduSim
    bash build_image.sh

Umieść paczkę fossbot_interface w katalogu ws_fossbot/src.
Przejdź do katalogu paczki i wykonaj:

    docker compose build

## Uruchomienie

    docker compose up

Konfiguracja graficzna została przygotowana dla WSL 2.

## Sterowanie

- Górna połowa okna - jazda do przodu.
- Dolna połowa okna - jazda do tyłu.
- Spacja lub prawy przycisk myszy - zatrzymanie.

## Zatrzymanie projektu

    docker compose down

## Autor

Mateusz Czerniejewski
