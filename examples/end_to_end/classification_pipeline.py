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
# classification_pipeline MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from models.classification.logistic_regression import LogisticRegression
from optimizers.gradient_descent import GradientDescent
from training.trainer import Trainer
from losses.binary_cross_entropy import BinaryCrossEntropy
from features.bias import add_bias


# Simple linearly separable dataset
X = [
    [2.0, 3.0],
    [1.0, 1.0],
    [2.5, 2.0],
    [0.5, 0.5],
]
y = [1, 0, 1, 0]

X = add_bias(X)

model = LogisticRegression(weights=[1.0, 1.0, 1.0])
optimizer = GradientDescent(lr=0.1)
loss = BinaryCrossEntropy()

trainer = Trainer(model, loss, optimizer)
trainer.train(X, y, epochs=500)

preds = model.forward(X)
print("Predictions:", preds)
print("Targets:     ", y)
