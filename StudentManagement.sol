
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract StudentManagement {

    // Structure to store student details
    struct Student {
        uint256 rollNo;
        string name;
        uint256 age;
        string course;
    }

    // Array to store student records
    Student[] public students;

    // Event to record student addition
    event StudentAdded(
        uint256 rollNo,
        string name,
        uint256 age,
        string course
    );

    // Function to add student data
    function addStudent(
        uint256 _rollNo,
        string memory _name,
        uint256 _age,
        string memory _course
    ) public {
        students.push(
            Student(_rollNo, _name, _age, _course)
        );

        emit StudentAdded(
            _rollNo,
            _name,
            _age,
            _course
        );
    }

    // Function to get student details
    function getStudent(
        uint256 _index
    ) public view returns (
        uint256,
        string memory,
        uint256,
        string memory
    ) {
        require(
            _index < students.length,
            "Student does not exist"
        );

        Student memory s = students[_index];

        return (
            s.rollNo,
            s.name,
            s.age,
            s.course
        );
    }

    // Function to get total number of students
    function getStudentCount()
        public
        view
        returns (uint256)
    {
        return students.length;
    }

    // Fallback function
    fallback() external payable {
        // Executes when calldata does not match
        // any existing function.
    }

    // Receive function for plain ETH transfers
    receive() external payable {
    }
}
