import subprocess

from ament_index_python.packages import get_package_share_path
import pytest
import xacro


def installed_models():
    robots_dir = get_package_share_path('youbot_description') / 'robots'
    model_paths = sorted(robots_dir.glob('*.urdf.xacro'))
    if not model_paths:
        raise FileNotFoundError(f'No *.urdf.xacro models found in {robots_dir}')
    return model_paths


@pytest.mark.parametrize('model_path', installed_models(), ids=lambda path: path.name)
def test_robot_description(model_path, tmp_path):
    description = xacro.process_file(str(model_path))
    urdf_path = tmp_path / model_path.stem
    urdf_path.write_bytes(description.toxml(encoding='utf-8'))
    subprocess.run(['check_urdf', str(urdf_path)], check=True)
