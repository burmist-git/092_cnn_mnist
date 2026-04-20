#!/bin/bash

function printHelp {
    echo " --> ERROR in input arguments "
    echo " -h  : help"
    echo " -d  : streamlit"
}

if [ $# -eq 0 ]; then
    printHelp
else
    if [ "$1" = "-d" ]; then
	streamlit run streamlit.py
    elif [ "$1" = "-h" ]; then
        printHelp
    else
        printHelp
    fi
fi

