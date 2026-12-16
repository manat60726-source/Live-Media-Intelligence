import tempfile
import unittest
from pathlib import Path
import cv2
import numpy as np
from animation import analyze_frames

class AnimationTests(unittest.TestCase):
    def test_synthetic_motion(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'motion.avi'
            writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*'MJPG'), 10, (64, 64))
            self.assertTrue(writer.isOpened())
            try:
                for i in range(12):
                    frame = np.zeros((64, 64, 3), dtype=np.uint8)
                    frame[20:36, i*3:i*3+16] = 255
                    writer.write(frame)
            finally:
                writer.release()
            report = analyze_frames(path)
            self.assertEqual(report['decoded_frames'], 12)
            self.assertFalse(report['semantic_analysis'])
            self.assertFalse(report['limit_reached'])
            self.assertIsNone(report['frames'][0]['motion'])
            self.assertTrue(all(r['motion'] > 0 for r in report['frames'][1:]))
            times = [r['timestamp_ms'] for r in report['frames']]
            self.assertTrue(all(b > a for a,b in zip(times,times[1:])))
            self.assertEqual(analyze_frames(path, 3)['decoded_frames'], 3)
            self.assertTrue(analyze_frames(path, 3)['limit_reached'])

    def test_reject_nonlocal(self):
        with self.assertRaises((ValueError, OSError)):
            analyze_frames('https://example.invalid/video.mp4')

    def test_invalid_limits(self):
        for limit in (0, -1, 18001, True, 1.5):
            with self.subTest(limit=limit), self.assertRaises(ValueError):
                analyze_frames('unused.avi', limit)
