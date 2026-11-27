# Test Evidence

Command: `python -m unittest -v`

```
test_blank_name_error (test_app.TestRoutes.test_blank_name_error) ... ok
test_remove_and_reset (test_app.TestRoutes.test_remove_and_reset) ... ok
test_score_105_shows_readable_error (test_app.TestRoutes.test_score_105_shows_readable_error) ... ok
test_valid_student_shows_average_and_pass (test_app.TestRoutes.test_valid_student_shows_average_and_pass) ... ok
test_1_average_80_90_is_85 (test_models.TestGradeBook.test_1_average_80_90_is_85) ... ok
test_2_score_105_rejected (test_models.TestGradeBook.test_2_score_105_rejected) ... ok
test_3_blank_name_rejected (test_models.TestGradeBook.test_3_blank_name_rejected) ... ok
test_4_nonnumeric_score_rejected (test_models.TestGradeBook.test_4_nonnumeric_score_rejected) ... ok
test_5_boundary_75_passes_74_99_fails (test_models.TestGradeBook.test_5_boundary_75_passes_74_99_fails) ... ok
test_6_fewer_than_two_scores_rejected (test_models.TestGradeBook.test_6_fewer_than_two_scores_rejected) ... ok
test_7_negative_score_rejected (test_models.TestGradeBook.test_7_negative_score_rejected) ... ok
test_8_nan_rejected (test_models.TestGradeBook.test_8_nan_rejected) ... ok

----------------------------------------------------------------------
Ran 12 tests in 0.026s

OK
```

## Manual browser checks (add your own screenshots here)
- [ ] Add Ana 80 / 90 -> average 85.00, Pass
- [ ] Add Ben 105 / 90 -> red error message, no row added
- [ ] Add blank name -> error message
- [ ] Add score 'abc' -> error message
- [ ] Add 75 / 75 -> Pass (boundary); 74 / 75.98 -> Fail
- [ ] Remove one student; Clear all
