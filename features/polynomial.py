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
# polynomial MODULE
# --------------------------------------------------
"""
Polynomial feature expansion
"""
# --------------------------------------------------
# imports
# --------------------------------------------------


# --------------------------------------------------
# polynomial features
# --------------------------------------------------
class PolynomialFeatures:
    def __init__(self, degree=2):
        self.degree = degree
    
    def fit_transform(self, X):
        return self.transform(X)
    
    def transform(self, X):
        out = []
        for row in X:
            features = []
            for x in row:
                for d in range(1, self.degree + 1):
                    features.append(x ** d)
            out.append(features)
        return out
