# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Log Pattern Detection Tool Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Machine Learning Pipeline (No Frameworks) - Implement regression and classification manually
# Skills: math, optimization, algorithms
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# data_loader_example MODULE
# --------------------------------------------------
"""
Simple hand-written loader (no pandas, no numpy)
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import os


def load_csv(path, delimiter=","):
    X = []
    y = []

    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    for line in lines[1:]:
        parts = (line.strip().split(delimiter) 
        if delimiter in line else [line.strip()])
        *features, target = parts
        X.append([float(x) for x in features])
        y.append(float(target))
    
    return X, y


# Example usage
if __name__ == "__main__":
    UTILS_DIR = os.path.dirname(__file__)
    file_path = os.path.join(UTILS_DIR, "toy_data.csv")
    X, y = load_csv(path=file_path)
    print("X:", X)
    print("y:", y)
