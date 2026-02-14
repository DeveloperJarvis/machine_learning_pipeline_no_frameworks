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
# feature_builder MODULE
# --------------------------------------------------
"""
Feature builder orchestrates feature transformation
"""
# --------------------------------------------------
# imports
# --------------------------------------------------


# --------------------------------------------------
# feature builder
# --------------------------------------------------
class FeatureBuilder:
    def __init__(self, transformers=None):
        self.transformers = transformers or []
    
    def fit_transform(self, X):
        for t in self.transformers:
            X = t.fit_transform(X)
        return X
    
    def transform(self, X):
        for t in self.transformers:
            X = t.transform(X)
        return X
