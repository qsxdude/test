from base_request import BaseRequest


class StoreApi(BaseRequest):
    def get_inventory(self):
        return self.request("get", "/store/inventory")

    def create_order(self, data):
        return self.request("post", "/store/order", json=data)

    def get_order(self, order_id):
        return self.request("get", f"/store/order/{order_id}")

    def delete_order(self, order_id):
        return self.request("delete", f"/store/order/{order_id}")
