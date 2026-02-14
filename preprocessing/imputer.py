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
# imputer MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------


# --------------------------------------------------
# imputer
# --------------------------------------------------
class Imputer:
    def __init__(self):
        self.means = None

    def fit_transform(self, X):
        # Compute column means ignoring None
        num_cols = len(X[0])
        self.means = []

        for col in range(num_cols):
            values = [
                row[col]
                for row in X
                if row[col] is not None
            ]
            mean_val = (sum(values) / len(values)
                        if values else 0.0)
            self.means.append(mean_val)
        
        # Replace None with mean
        X_out = []
        for row in X:
            new_row = []
            for i, val in enumerate(row):
                if val is None:
                    new_row.append(self.means[i])
                else:
                    new_row.append(val)
            X_out.append(new_row)
        
        return X_out
