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
# confusion_matrix MODULE
# --------------------------------------------------
"""
Confusion matrix utilities
"""
# --------------------------------------------------
# imports
# --------------------------------------------------


def confusion_matrix(y_true, y_pred):
    tp = sum(1 for y, p in zip(y_true, y_pred) 
             if y == 1 and p == 1)
    tn = sum(1 for y, p in zip(y_true, y_pred) 
             if y == 0 and p == 0)
    fp = sum(1 for y, p in zip(y_true, y_pred) 
             if y == 0 and p == 1)
    fn = sum(1 for y, p in zip(y_true, y_pred) 
             if y == 1 and p == 0)
    
    return {
        "TP": tp,
        "TN": tn,
        "FP": fp,
        "FN": fn,
    }
