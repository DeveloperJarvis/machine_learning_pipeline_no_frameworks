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
# scaler MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------


# --------------------------------------------------
# standard scaler
# --------------------------------------------------
class StandardScalar:
    def __init__(self):
        self.means = None
        self.stds = None

    def fit_transform(self, X):
        n = len(X)
        num_cols = len(X[0])

        self.means = []
        self.stds = []

        # compute mean
        for col in range(num_cols):
            mean = sum(row[col] for row in X) / n
            self.means.append(mean)
        
        # compute std
        for col in range(num_cols):
            variance = sum(
                row[col] - self.means[col] ** 2
                for row in X
            ) / n
            self.stds.append(variance ** 0.5 or 1.0)
        
        # scale
        X_scaled = []
        for row in X:
            new_row = []
            for i in range(num_cols):
                new_row.append(
                    (row[i] - self.means[i]) / self.stds[i]
                )
            X_scaled.append(new_row)
        
        return X_scaled


# --------------------------------------------------
# min max scaler
# --------------------------------------------------
class MinMaxScalar:
    def __init__(self):
        self.mins = None
        self.maxs = None

    def fit_transform(self, X):
        num_cols = len(X[0])

        self.mins = [
            min(row[col] for row in X)
            for col in range(num_cols)
        ]

        self.maxs = [
            max(row[col] for row in X)
            for col in range(num_cols)
        ]

        X_scaled = []
        for row in X:
            new_row = []
            for i in range(num_cols):
                denom = self.maxs[i] - self.mins[i]
                denom = denom if denom != 0 else 1.0
                new_row.append(
                    (row[i] - self.mins[i]) / denom
                )
            X_scaled.append(new_row)
        
        return X_scaled
