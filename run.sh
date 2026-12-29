#!/bin/bash

PROJECT="sochi-ski-resort"

if ! command -v git &> /dev/null; then
    echo "### Install Git..."
    sudo apt update
    sudo apt install -y git
fi

echo "### Create venv..."
echo
python3 -m venv ./$PROJECT


./$PROJECT/bin/python -m pip install requests

cd $PROJECT
echo

echo "### Clone project $PROJECT..."
echo
git clone https://github.com/mmip-labs/sochi-krasnaja-polyna.git
echo

echo "### cd sochi-krasnaja-polyna && ../bin/python3 spam-hotels.py"
echo
cd sochi-krasnaja-polyna && ../bin/python3 spam-hotels.py
