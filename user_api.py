from base_request import BaseRequest


class UserApi(BaseRequest):
    def create_user(self, data):
        return self.request("post", "/user", json=data)

    def get_user(self, username):
        return self.request("get", f"/user/{username}")

    def update_user(self, username, data):
        return self.request("put", f"/user/{username}", json=data)

    def delete_user(self, username):
        return self.request("delete", f"/user/{username}")