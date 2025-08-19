def have_common_elements(list1, list2):
    # Use set intersection to check for common elements
    common_elements = set(list1) & set(list2)
    if common_elements:
        return True, common_elements
    return False, None

def main():
    try:
        # Input two lists
        list1 = input("Enter the first list of elements (comma-separated): ").split(',')
        list2 = input("Enter the second list of elements (comma-separated): ").split(',')
        
        # Remove any extra spaces from inputs
        list1 = [item.strip() for item in list1]
        list2 = [item.strip() for item in list2]
        
        # Check for common elements
        has_common, common_elements = have_common_elements(list1, list2)
        
        # Output the result
        if has_common:
            print(f"The lists have common elements: {common_elements}")
        else:
            print("The lists do not have any common elements.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
