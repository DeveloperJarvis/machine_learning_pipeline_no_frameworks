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
# softmax_classifier MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from maths.numerical_stability import stable_softmax


# --------------------------------------------------
# softmax classifier
# --------------------------------------------------
class SoftmaxClassifier:
    def __init__(self, num_featues=2, num_classes=2):
        self.num_featues = num_featues
        self.num_classes = num_classes

        # simple weight matrix initiailizaed to zeros
        self.weights = [
            [0.0 for _ in range(num_featues)]
            for _ in range(num_classes)
        ]

    def forward(self, X):
        outputs = []
        for row in X:
            logits = [
                sum(w * x for  w, x in zip(class_w, row))
                for class_w in self.weights
            ]
            outputs.append(stable_softmax(logits))
        return outputs
    
    def predict(self, X):
        probs = self.forward(X)
        return [
            max(range(self.num_classes),
                key=lambda i: p[i])
            for p in probs
        ]
    
    def gradients(self, X, y):
        # simple dummy gradient for shape test
        return [0.0 for _ in range(self.num_classes)]
