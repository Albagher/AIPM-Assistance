import unittest
from app import app, tasks

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        tasks.clear()

    def tearDown(self):
        pass

    def test_1_index_loads(self):
        """Test that the index page loads correctly."""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Task Manager", response.data)

    def test_2_add_task(self):
        """Test adding a task."""
        response = self.app.post('/add', data={'task': 'Test Task'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)

        # Check if the task is on the page
        response = self.app.get('/')
        self.assertIn(b'Test Task', response.data)

    def test_3_delete_task(self):
        """Test deleting a task."""
        # First add a task to delete
        self.app.post('/add', data={'task': 'Task to delete'}, follow_redirects=True)

        # Now delete it
        response = self.app.get('/delete/0', follow_redirects=True)
        self.assertEqual(response.status_code, 200)

        # Check it's gone
        response = self.app.get('/')
        self.assertNotIn(b'Task to delete', response.data)

if __name__ == '__main__':
    unittest.main()
