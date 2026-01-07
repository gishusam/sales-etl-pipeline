from utils.logger import logger

def clean_product_data(raw_data: list) -> list:
    """
    Transform raw product data:
     -Remove fields we don't need
     -Ensure correct data types
     -Rename keys for consistency
    """

    transformed = []

    try:
        for item in raw_data:
            rating = item.get("rating", {}) or {}
            
            transformed_item = {
                "id": int(item.get("id")),

                "title": item.get("title"),
                "price": float(item.get("price")) if item.get("price") is not None else None,
                "description": item.get("description"),
                "category": item.get("category"),
                "image": item.get("image"),

                "rating_rate": float(rating.get("rate")) if rating.get("rate") is not None else None,
                "rating_count": int(rating.get("count")) if rating.get("count") is not None else None,
            }

            transformed.append(transformed_item)

        logger.info(f"Transformation completed. {len(transformed)} items processed.")

        return transformed
        
    except Exception as e:
        logger.error(f"Error during transformation: {e}")
        raise e 