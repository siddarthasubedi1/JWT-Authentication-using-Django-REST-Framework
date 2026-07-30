import React, { useEffect, useState } from "react";

const ProductList = () => {
    const [users, setUsers] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect(() => {
        fetch("http://127.0.0.1:8000/api/user/register/")
            .then((response) => response.json())
            .then((data) => {
                console.log("API Response :", data);
                console.log("Users :", data.users);

                // Save all users from the API response
                setUsers(data.users);

                setLoading(false);
            })
            .catch((error) => {
                console.error("Error fetching register :", error);

                setError("Failed to load data.");

                setLoading(false);
            });
    }, []);

    if (loading) {
        return <h1>Loading...</h1>;
    }

    if (error) {
        return <h1>{error}</h1>;
    }

    return (
        <div>
            <h1>All Registered Users</h1>

            {users.length > 0 ? (
                users.map((user) => (
                    <div key={user.id}>
                        <p>ID : {user.id}</p>

                        <p>Email : {user.email}</p>

                        <p>Name : {user.name}</p>

                        <p>
                            Terms and Conditions : {String(user.tc)}
                        </p>

                        <p>
                            Active : {String(user.is_active)}
                        </p>

                        <p>
                            Admin : {String(user.is_admin)}
                        </p>

                        <hr />
                    </div>
                ))
            ) : (
                <h2>No Users Found</h2>
            )}
        </div>
    );
};

export default ProductList;