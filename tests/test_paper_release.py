"""Check paper release links and the downloader's repository selection."""

from pathlib import Path
import sys
import types
import unittest
from unittest.mock import Mock, patch

from scripts import download_dataset


ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/'
PAPER = {
    'Galaxea R1': [(191, 'R1/gearbox_task1/sim/hdf5'), (216, 'R1/gearbox_task1/real/h5'), (220, 'R1/gearbox_task3/real/h5'), None, None],
    'Galaxea R1 Lite': [(110, 'R1_Lite/gearbox_task1/sim/hdf5'), (199, 'R1_Lite/gearbox_task1/real/h5'), (199, 'R1_Lite/gearbox_task3/real/h5'), (58, 'R1_Lite/taskboard/sim/lerobot_v3/full_success'), (51, 'R1_Lite/taskboard/real/lerobot_v3')],
    'Galaxea R1 Pro': [(103, 'R1_Pro/gearbox_task1/sim/hdf5'), (120, 'R1_Pro/gearbox_task1/real/lerobot_v3'), (120, 'R1_Pro/gearbox_task3/real/lerobot_v3'), (50, 'R1_Pro/taskboard/sim/lerobot_v3/full_success'), None],
    'PiPER': [(100, 'Piper/gearbox_task1/sim/lerobot_v3'), (104, 'Piper/gearbox_task1/real/lerobot_v2.1'), (105, 'Piper/gearbox_task3/real/lerobot_v2.1'), (100, 'Piper/taskboard/sim/lerobot_v3'), (102, 'Piper/taskboard/real/lerobot_v2.1')],
}


class PaperReleaseTests(unittest.TestCase):
    def test_readme_table_matches_paper_counts_and_directories(self):
        text = (ROOT / 'README.md').read_text(encoding='utf-8')
        section = text.split('## Dataset Download', 1)[1].split('## Dataset Loading', 1)[0]
        rows = {cells[0].strip(): cells[1:6] for line in section.splitlines()
                if line.startswith('|') and len(cells := line.strip('|').split('|')) == 6}
        for robot, expected in PAPER.items():
            with self.subTest(robot=robot):
                self.assertIn(robot, rows)
                for cell, item in zip(rows[robot], expected):
                    if item is None:
                        self.assertEqual(cell.strip(), '—')
                    else:
                        count, path = item
                        self.assertEqual(cell.strip(), f'[{count}]({BASE}{path})')

    def test_inventory_links_match_paper_directories(self):
        text = (ROOT / 'docs/release_inventory.md').read_text(encoding='utf-8')
        for items in PAPER.values():
            for item in items:
                if item is not None:
                    count, path = item
                    self.assertIn(f'[{count} — `{path}`]({BASE}{path})', text)

    def test_downloader_uses_paper_repository_and_forwards_filters(self):
        snapshot = Mock(return_value='downloaded')
        hub = types.ModuleType('huggingface_hub')
        hub.snapshot_download = snapshot
        with patch.dict(sys.modules, {'huggingface_hub': hub}):
            download_dataset.download_dataset(
                'data/output',
                include=['Piper/taskboard/sim/lerobot_v3/**'],
                exclude=['Piper/taskboard/sim/lerobot_v3/partial_success/**'],
            )
        self.assertEqual(snapshot.call_args.kwargs['repo_id'], 'rocochallenge1/roco-gearbox-taskboard')
        self.assertEqual(snapshot.call_args.kwargs['allow_patterns'], ['Piper/taskboard/sim/lerobot_v3/**'])
        self.assertEqual(snapshot.call_args.kwargs['ignore_patterns'], ['Piper/taskboard/sim/lerobot_v3/partial_success/**'])
        self.assertEqual(snapshot.call_args.kwargs['repo_type'], 'dataset')


if __name__ == '__main__':
    unittest.main()
