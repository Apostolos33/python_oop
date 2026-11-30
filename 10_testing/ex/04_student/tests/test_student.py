from unittest import TestCase, main

from project.student import Student


class StudentTest(TestCase):
    def setUp(self) -> None:
        self.student1 = Student("Test student 1", {"Python": ["n1", "n2", "n3"],
                                                   "JS": ["n1", "n2"]})
        self.student2 = Student("Test student 2")

    def test_init_with_courses(self):
        self.assertEqual("Test student 1", self.student1.name)
        self.assertEqual({"Python": ["n1", "n2", "n3"],
                                                   "JS": ["n1", "n2"]},
                         self.student1.courses)
        self.assertIsInstance(self.student1.name, str)
        self.assertIsInstance(self.student1.courses, dict)

    def test_init_without_courses(self):
        self.assertEqual("Test student 2", self.student2.name)
        self.assertEqual({}, self.student2.courses)
        self.assertIsInstance(self.student2.name, str)
        self.assertIsInstance(self.student2.courses, dict)

    def test_enroll_in_existing_course(self):
        result = self.student1.enroll("Python", ["n4", "n5"])
        self.assertEqual({"Python": ["n1", "n2", "n3", "n4", "n5"],
                                                   "JS": ["n1", "n2"]},
                         self.student1.courses)
        self.assertEqual("Course already added. Notes have been updated.", result)

        result = self.student1.enroll("Python", ["n6", "n7"], "N")
        self.assertEqual({"Python": ["n1", "n2", "n3", "n4", "n5", "n6", "n7"],
                          "JS": ["n1", "n2"]},
                         self.student1.courses)
        self.assertEqual("Course already added. Notes have been updated.", result)

    def test_enroll_not_existing_course_with_y(self):
        result = self.student1.enroll("SQL", ["n1", "n2"], "Y")
        self.assertEqual("Course and course notes have been added.", result)
        self.assertIn("SQL", self.student1.courses)
        self.assertEqual(["n1", "n2"], self.student1.courses["SQL"])

    def test_enroll_not_existing_course_with_empty_string(self):
        result = self.student1.enroll("SQL", ["n1", "n2"], "")
        self.assertEqual("Course and course notes have been added.", result)
        self.assertIn("SQL", self.student1.courses)
        self.assertEqual(["n1", "n2"], self.student1.courses["SQL"])

    def test_enroll_not_existing_course_not_adding_notes(self):
        result = self.student1.enroll("SQL", ["n1", "n2"], "N")
        self.assertEqual("Course has been added.", result)
        self.assertIn("SQL", self.student1.courses)
        self.assertEqual([], self.student1.courses["SQL"])

    def test_add_notes_existing_course(self):
        result = self.student1.add_notes("Python", ["n4", "n5"])
        self.assertEqual("Notes have been updated", result)
        self.assertIn(["n4", "n5"], self.student1.courses["Python"])

    def test_add_notes_non_existing_course_raises(self):
        with self.assertRaises(Exception) as ex:
            self.student1.add_notes("SQL", ["n1", "n2"])
        self.assertEqual("Cannot add notes. Course not found.", str(ex.exception))

    def test_leave_course_existing_course(self):
        result = self.student1.leave_course("Python")
        self.assertEqual("Course has been removed", result)
        self.assertEqual({"JS": ["n1", "n2"]}, self.student1.courses)

    def test_leave_course_non_existing_course_raises(self):
        with self.assertRaises(Exception) as ex:
            self.student1.leave_course("SQL")
        self.assertEqual("Cannot remove course. Course not found.", str(ex.exception))

if __name__ == "__main__":
    main()