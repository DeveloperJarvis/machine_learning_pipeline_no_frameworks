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
# regression_pipeline MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from models.regression.linear_regression import LinearRegression
from optimizers.gradient_descent import GradientDescent
from training.trainer import Trainer
from losses.mse import MeanSquaredError
from features.bias import add_bias


# y = 2x + 1
X = [[0], [1], [2], [3]]
y = [1, 3, 5, 7]

X = add_bias(X)

model = LinearRegression(weights=[0.0, 0.0])
optimizer = GradientDescent(lr=0.1)
loss = MeanSquaredError()

trainer = Trainer(model, loss, optimizer)
trainer.train(X, y, epochs=1000)

preds = model.predict(X)
print("Predictions:", preds)
print("Targets:     ", y)
