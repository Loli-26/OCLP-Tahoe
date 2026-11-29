"""
os_data.py: OS Version Data
"""

import enum


class os_data(enum.IntEnum):
    # OS Versions, Based off Major Kernel Version
    cheetah       = 4
    puma          = 5
    jaguar        = 6
    panther       = 7
    tiger         = 8
    leopard       = 9
    snow_leopard  = 10
    lion          = 11
    mountain_lion = 12
    mavericks     = 13
    yosemite      = 14
    el_capitan    = 15
    sierra        = 16
    high_sierra   = 17
    mojave        = 18
    catalina      = 19
    big_sur       = 20
    monterey      = 21
    ventura       = 22
    sonoma        = 23
    sequoia       = 24
    tahoe         = 25
    max_os        = 99


class os_conversion:

    @staticmethod
    def os_to_kernel(os: str) -> int:
        """
        Convert OS version to major XNU version

        Parameters:
            os (str): OS version

        Returns:
            int: Major XNU version
        """
        if os.startswith("10."):
            return int(os.split(".")[1]) + 4
        major = int(os.split(".")[0])
        if major >= 26:
            return major - 1
        return major + 9

    @staticmethod
    def kernel_to_os(kernel: int) -> str:
        """
        Convert major XNU version to OS version

        Parameters:
            kernel (int): Major XNU version

        Returns:
            str: OS version
        """
        if kernel >= os_data.tahoe:
            return str(kernel + 1)
        if kernel >= os_data.big_sur:
            return str(kernel - 9)
        return f"10.{kernel - 4}"

    @staticmethod
    def is_os_newer(source_major: int, source_minor: int, target_major: int, target_minor: int) -> bool:
        """
        Check if OS version 1 is newer than OS version 2

        Parameters:
            source_major (int): Major XNU version of OS version 1
            source_minor (int): Minor XNU version of OS version 1
            target_major (int): Major XNU version of OS version 2
            target_minor (int): Minor XNU version of OS version 2

        Returns:
            bool: True if OS version 1 is newer than OS version 2
        """
        if source_major < target_major:
            return True
        if source_major == target_major:
            return source_minor < target_minor
        return False

    @staticmethod
    def convert_kernel_to_marketing_name(kernel: int) -> str:
        """
        Convert major XNU version to Marketing name

        Parameters:
            kernel (int): Major XNU version

        Returns:
            str: Marketing name of OS
        """
        try:
            os_name = os_data(kernel).name
            os_name = os_name.replace("_", " ")
            os_name = os_name.title()
        except ValueError:
            os_name = os_conversion.kernel_to_os(kernel)

        return os_name

    @staticmethod
    def convert_marketing_name_to_kernel(marketing_name: str) -> int:
        """
        Convert Marketing Name to major XNU version

        Parameters:
            marketing_name (str): Marketing Name of OS

        Returns:
            int: Major XNU version
        """
        try:
            os_kernel = os_data[marketing_name.lower().replace(" ", "_")]
        except KeyError:
            os_kernel = 0

        return int(os_kernel)

    @staticmethod
    def find_largest_build(build_array: list) -> str:
        """
        Find the newest version within an array of versions
        These builds will have both numbers and letters in the version
        ex:
        [
            "22A5295i",
            "22A5266r",
            "22A5286j",
            "22A5295h",
        ]
        """
        max_length = 0
        build_array_split = []
        final_build = ""

        for build in build_array:
            list_build = list(build)
            if len(list_build) > max_length:
                max_length = len(list_build)
            build_array_split.append(list_build)

        for build in build_array_split:
            while len(build) < max_length:
                build.append("0")

        for build in build_array_split:
            for entry in build:
                if not entry.isdigit():
                    build[build.index(entry)] = ord(entry)

        for build_outer_loop in build_array_split:
            for build_inner_loop in list(build_array_split):
                for i in range(len(build_outer_loop)):
                    if int(build_outer_loop[i]) > int(build_inner_loop[i]):
                        build_array_split.remove(build_inner_loop)
                        break
                    if int(build_outer_loop[i]) < int(build_inner_loop[i]):
                        break

        for entry in build_array_split[0]:
            if int(entry) > 9:
                final_build += chr(entry)
            else:
                final_build += str(entry)

        for build in build_array:
            if final_build.startswith(build):
                remaining_strings = final_build.split(build)[1]
                if all(char == "0" for char in remaining_strings):
                    final_build = build

        return final_build
