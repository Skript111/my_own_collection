#!/usr/bin/python
# -*- coding: utf-8 -*-

from __future__ import absolute_import, division, print_function
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module
short_description: Creates a text file on the remote host
version_added: "1.0.0"
description:
  - Creates a text file with the given content at the given path.
  - Idempotent and supports check mode.
options:
  path:
    description: Full path to the file to create.
    required: true
    type: str
  content:
    description: Content to write into the file.
    required: true
    type: str
author:
  - Skript111
'''

EXAMPLES = r'''
- name: Create a file
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/example.txt
    content: "hello world\n"
'''

RETURN = r'''
path:
  description: Path of the created file.
  type: str
  returned: always
  sample: /tmp/example.txt
message:
  description: Human readable result.
  type: str
  returned: always
  sample: File created or updated
'''

import os

from ansible.module_utils.basic import AnsibleModule


def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True),
    )

    result = dict(changed=False, path='', message='')
    module = AnsibleModule(argument_spec=module_args, supports_check_mode=True)

    path = module.params['path']
    content = module.params['content']
    result['path'] = path

    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            if f.read() == content:
                result['message'] = 'File already exists with the same content'
                module.exit_json(**result)

    if module.check_mode:
        result['changed'] = True
        result['message'] = 'File would be created or updated'
        module.exit_json(**result)

    directory = os.path.dirname(path)
    if directory and not os.path.isdir(directory):
        os.makedirs(directory)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

    result['changed'] = True
    result['message'] = 'File created or updated'
    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()
