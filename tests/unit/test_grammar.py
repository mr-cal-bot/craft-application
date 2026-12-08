# This file is part of craft_application.
#
# Copyright 2024 Canonical Ltd.
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU Lesser General Public License version 3, as
# published by the Free Software Foundation.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranties of MERCHANTABILITY,
# SATISFACTORY QUALITY, or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public License along
# with this program.  If not, see <http://www.gnu.org/licenses/>.
"""Unit tests for craft-application grammar process."""

import typing

import pydantic
import pytest
from craft_application.errors import CraftValidationError
from craft_application.grammar import post_process_grammar_value, prepare_grammar
from craft_application.models.grammar import (
    GrammarAwareProject,
    _GrammarAwarePart,
)


@pytest.mark.parametrize(
    ("part"),
    [
        ({}),
        (
            {
                "plugin": "nil",
            }
        ),
        (
            {
                "source": ".",
            }
        ),
        (
            {
                "build-environment": [{"MESSAGE": "A"}, {"NAME": "B"}],
                "build-packages": ["C", "D"],
            }
        ),
        (
            {
                "build-snaps": ["G", "H"],
                "stage-snaps": ["I", "J"],
                "parse-info": ["K", "L"],
            }
        ),
        (
            {
                "parse-info": ["K", "L"],
            }
        ),
        (
            {
                "build-slices": ["A", "B"],
            }
        ),
        (
            {
                "source": ".",
                "build-environment": [{"MESSAGE": "A"}, {"NAME": "B"}],
                "build-packages": ["C", "D"],
                "stage-packages": ["E", "F"],
                "build-snaps": ["G", "H"],
                "stage-snaps": ["I", "J"],
                "parse-info": ["K", "L"],
            }
        ),
        (
            {
                "source": ".",
                "build-environment": [{"MESSAGE": "A"}, {"NAME": "B"}],
                "build-packages": ["C", "D"],
                "stage-packages": ["E", "F"],
                "build-snaps": ["G", "H"],
                "stage-snaps": ["I", "J"],
                "parse-info": ["K", "L"],
                "extra": "extra",
            }
        ),
        (
            {
                "extra": "extra",
            }
        ),
    ],
)
def test_grammar_aware_part(part):
    """Test the grammar-aware part should be able to parse the input data."""
    _GrammarAwarePart(**part)


@pytest.mark.parametrize(
    ("part"),
    [
        (
            {
                "source": {},
            }
        ),
        (
            {
                "build-environment": [{"MESSAGE": "A", "NAME": "B"}],
            }
        ),
        (
            {
                "build-snaps": [None, "H"],
            }
        ),
        (
            {
                "parse-info": {"K": "L"},
            }
        ),
    ],
)
def test_grammar_aware_part_error(part):
    """Test the grammar-aware part should be able to report error."""
    with pytest.raises(pydantic.ValidationError):
        _GrammarAwarePart(**part)


@pytest.mark.parametrize(
    ("project"),
    [
        (
            {
                "name": "empty",
                "title": "A most basic project",
                "version": "git",
                "base": ["ubuntu", "22.04"],
                "parts": {"my-part": {"plugin": None}},
            }
        ),
        (
            {
                "name": "empty",
                "title": "A most basic project",
                "version": "git",
                "base": ["ubuntu", "22.04"],
                "parts": {"my-part": {"plugin": None}, "my-part2": {"plugin": None}},
            }
        ),
        (
            {
                "name": "empty",
                "title": "A most basic project",
                "version": "git",
                "base": ["ubuntu", "22.04"],
                "parts": {
                    "my-part": {
                        "source": ".",
                        "build-environment": [{"MESSAGE": "A"}, {"NAME": "B"}],
                        "build-packages": ["C", "D"],
                        "stage-packages": ["E", "F"],
                        "build-snaps": ["G", "H"],
                        "stage-snaps": ["I", "J"],
                        "parse-info": ["K", "L"],
                    }
                },
            }
        ),
        (
            {
                "name": "empty",
                "title": "A most basic project",
                "version": "git",
                "base": ["ubuntu", "22.04"],
                "parts": {
                    "my-part": {
                        "source": ".",
                        "build-environment": [{"MESSAGE": "A"}, {"NAME": "B"}],
                        "build-packages": ["C", "D"],
                        "stage-packages": ["E", "F"],
                        "build-snaps": ["G", "H"],
                        "stage-snaps": ["I", "J"],
                        "parse-info": ["K", "L"],
                    },
                    "my-part2": {
                        "source": ".",
                        "stage-packages": ["E", "F"],
                        "build-snaps": ["G", "H"],
                        "parse-info": ["K", "L"],
                        "extra": "extra",
                    },
                },
            }
        ),
        (
            {  # No "parts" defined - gets coerced to an empty dict of parts.
                "name": "empty",
                "title": "A most basic project",
                "version": "git",
                "base": ["ubuntu", "22.04"],
            }
        ),
        (
            {  # Same as above, but without coercion.
                "name": "empty",
                "title": "A most basic project",
                "version": "git",
                "base": ["ubuntu", "22.04"],
                "parts": {},
            }
        ),
    ],
)
def test_grammar_aware_project(project):
    """Test the grammar-aware part should be able to parse the input data."""
    GrammarAwareProject.validate_grammar(project)


@pytest.mark.parametrize(
    ("project"),
    [
        (
            {
                "name": "empty",
                "title": "A most basic project",
                "version": "git",
                "base": ["ubuntu", "22.04"],
                "parts": {
                    "my-part": {
                        "source": ".",
                        "build-environment": [{"MESSAGE": "A", "NAME": "B"}],
                        "build-packages": ["C", "D"],
                        "stage-packages": ["E", "F"],
                        "build-snaps": ["G", "H"],
                        "stage-snaps": ["I", "J"],
                        "parse-info": ["K", "L"],
                    }
                },
            }
        ),
        (
            {
                "name": "empty",
                "title": "A most basic project",
                "version": "git",
                "base": ["ubuntu", "22.04"],
                "parts": ["my-part"],
            }
        ),
        (
            {
                "name": "empty",
                "title": "A most basic project",
                "version": "git",
                "base": ["ubuntu", "22.04"],
                "parts": {None: {}},
            }
        ),
    ],
)
def test_grammar_aware_project_error(project):
    """Test the grammar-aware project should be able to report error."""
    with pytest.raises(pydantic.ValidationError):
        GrammarAwareProject.validate_grammar(project)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        pytest.param("entry", ["entry"], id="string"),
        pytest.param(["entry"], ["entry"], id="list-of-strings"),
        pytest.param(
            [{"on amd64": ["entry"]}],
            [{"on amd64": ["entry"]}],
            id="grammar-clauses",
        ),
        pytest.param(
            [{"on amd64": ["a"]}, "b"],
            [{"on amd64": ["a"]}, "b"],
            id="mixed-clauses-and-strings",
        ),
        pytest.param([], [], id="empty-list"),
    ],
)
def test_prepare_grammar(value, expected):
    """Values that can contain grammar are returned in grammar form."""
    assert prepare_grammar(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        pytest.param(42, id="int"),
        pytest.param({"a": "b"}, id="plain-dict"),
        pytest.param(None, id="none"),
        pytest.param([{"on amd64": ["a"]}, 42], id="invalid-item"),
        pytest.param([{1: "a"}], id="non-string-clause-key"),
    ],
)
def test_prepare_grammar_without_grammar(value):
    """Values that cannot contain grammar return None."""
    assert prepare_grammar(value) is None


@pytest.mark.parametrize(
    ("value_type", "processed", "expected"),
    [
        pytest.param(list[str], ["a"], ["a"], id="list"),
        pytest.param(list, ["a"], ["a"], id="bare-list"),
        pytest.param(typing.Any, ["a"], ["a"], id="any"),
        pytest.param(str, ["a"], "a", id="scalar"),
        pytest.param(str, [], None, id="scalar-empty"),
        pytest.param(dict[str, str], [{"a": "b"}], {"a": "b"}, id="dict"),
        pytest.param(dict[str, str], [], None, id="dict-empty"),
    ],
)
def test_post_process_grammar_value(value_type, processed, expected):
    """Primitives are assembled according to the declared value type."""
    assert post_process_grammar_value(processed, value_type, {}) == expected


def test_post_process_grammar_value_dict_duplicates():
    with pytest.raises(CraftValidationError, match="Duplicate keys"):
        post_process_grammar_value([{"a": "b"}, {"a": "c"}], dict[str, str], {})
